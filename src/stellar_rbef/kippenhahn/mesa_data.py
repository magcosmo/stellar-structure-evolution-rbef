import os
import numpy as np
import numpy.ma as ma
import h5py
from collections import OrderedDict

#class to extract a mesa data file.
class mesa_data:
    def __init__(self, history_file, only_read_header = False, read_data = True, read_data_cols = [],
            clean_data = True, sample_every_n = 1, is_hdf5 = False):
        self.filename = history_file
        self.is_hdf5 = is_hdf5
        #header is a dictionary with the general info from the second and third line of file
        self.header = {}
        self.header_num = {}
        #columns is a dictionary which gives the column number (minus 1) corresponding to the key
        self.columns = {}
        columns = []
        if not is_hdf5:
            file = open(self.filename, "r")
            #first line is not used
            file.readline()
            #following two lines have header data
            header_names = file.readline().split()
            header_vals = file.readline().split()
            i = 0
            for i, header_name in enumerate(header_names):
                #need to properly account for these new columns
                if header_name in ["version_number", "compiler", "build", "MESA_SDK_version", "date", "math_backend"]:
                    continue
                self.header[header_name] = float(header_vals[i])
                self.header_num[header_name] = i
                i+=1
            if only_read_header:
                file.close()
                return
            #next line is empty
            file.readline()
            #following two lines have column data
            nums = file.readline().split()
            names = file.readline().split()
            for i, name in enumerate(names):
                self.columns[name] = int(nums[i])-1
                columns.append(name)
            file.close()
        else:
            file = h5py.File(self.filename, "r")
            header_names = file['header_names'][:]
            header_vals = file['header_vals'][:]
            for i in range(len(header_names)):
                key = header_names[i].decode('utf-8')
                self.header[key] = header_vals[i]
                self.header_num[key] = i
            columns = file['data_names'][:].tolist()
            for i, col in enumerate(columns):
                self.columns[col.decode('utf-8')] = i
                columns[i] = col.decode('utf-8')
            file.close()

        if not read_data:
            return

        if len(read_data_cols) == 0:
            read_data_cols = columns
        self.read_data(read_data_cols, clean_data = clean_data)


    def read_data(self, column_names, clean_data = True, sample_every_n = 1):
        """
        Leitura robusta de dados para history.data (com skiprows fixo) e
        profile*.data (parser tolerante a headers variáveis).
        Mantém a lógica original de clean_data e sample_every_n.
        """
        import re
        # sempre incluir model_number se existir
        if "model_number" not in column_names and "model_number" in self.columns:
            column_names.append("model_number")

        # evitar nomes duplicados mantendo ordem
        from collections import OrderedDict
        column_names = list(OrderedDict.fromkeys(column_names))
        self.read_columns = column_names

        fname = os.path.basename(self.filename).lower()

        # --- caso especial: ficheiros HDF5 (mantém comportamento original) ---
        if self.is_hdf5:
            file = h5py.File(self.filename, "r")
            data = file['data_vals'][:, sorted([self.columns[k] for k in column_names])]
            data = data.transpose()
            file.close()
            # construir self.data como antes
            self.data = {}
            if len(data.shape) > 1:
                for i, column in enumerate(column_names):
                    self.data[column] = data[i]
            else:
                self.data[column_names[0]] = data
        else:
            # --- se for um profile*.data: usar leitor robusto ---
            if 'profile' in fname:
                # função local para leitura robusta (similar ao read_profile_robust)
                with open(self.filename, 'r') as f:
                    lines = f.readlines()
                # encontrar header line que contenha 'zone' e 'mass'
                header_idx = None
                for i, L in enumerate(lines[:400]):
                    if re.search(r'\bzone\b', L) and re.search(r'\bmass\b', L):
                        header_idx = i
                        break
                if header_idx is None:
                    raise RuntimeError("mesa_data.read_data: não encontrou linha de header com 'zone mass' em " + self.filename)
                # encontrar início dos dados: primeira linha que começa com número (zona)
                data_start = None
                for j in range(header_idx+1, len(lines)):
                    if re.match(r'^\s*\d+\s+', lines[j]):
                        data_start = j
                        break
                if data_start is None:
                    # fallback: procurar linha com >=4 números
                    for j in range(header_idx+1, len(lines)):
                        nums = re.findall(r'[-+]?\d*\.\d+(?:[eEdD][-+]?\d+)?|[-+]?\d+(?:[eEdD][-+]?\d+)?', lines[j].replace('D','e').replace('d','e'))
                        if len(nums) >= 4:
                            data_start = j
                            break
                if data_start is None:
                    raise RuntimeError("mesa_data.read_data: não detectou início dos dados em " + self.filename)

                # extrair tokens (colnames do header)
                header_block = ''.join(lines[header_idx:data_start])
                tokens = re.findall(r'[A-Za-z0-9_]+', header_block)
                if 'zone' in tokens:
                    tokens = tokens[tokens.index('zone'):]
                parsed_colnames = tokens

                # ler só linhas numéricas a partir de data_start
                numeric_rows = []
                for L in lines[data_start:]:
                    if L.strip() == '':
                        continue
                    nums = re.findall(r'[-+]?\d*\.\d+(?:[eEdD][-+]?\d+)?|[-+]?\d+(?:[eEdD][-+]?\d+)?', L.replace('D','e').replace('d','e'))
                    if not nums:
                        continue
                    try:
                        row = [float(x) for x in nums]
                        numeric_rows.append(row)
                    except:
                        continue

                if len(numeric_rows) == 0:
                    raise RuntimeError("mesa_data.read_data: sem linhas numéricas em " + self.filename)

                # normalizar colunas: pad/truncate para tabela regular
                ncols = max(len(r) for r in numeric_rows)
                norm_rows = []
                for r in numeric_rows:
                    if len(r) < ncols:
                        r = r + [float('nan')] * (ncols - len(r))
                    elif len(r) > ncols:
                        r = r[:ncols]
                    norm_rows.append(r)
                arr = np.array(norm_rows)           # shape (nrows, ncols)
                arrT = arr.T                        # shape (ncols, nrows)

                # ajustar parsed_colnames para cobrir todas as colunas
                if len(parsed_colnames) < arrT.shape[0]:
                    extra = ['col%02d' % i for i in range(len(parsed_colnames)+1, arrT.shape[0]+1)]
                    parsed_colnames = parsed_colnames + extra[:arrT.shape[0] - len(parsed_colnames)]

                # construir dicionário de dados
                all_data = {}
                for i, name in enumerate(parsed_colnames):
                    if i < arrT.shape[0]:
                        all_data[name] = arrT[i]
                    else:
                        all_data[name] = np.zeros(arrT.shape[1])

                # agora preencher self.data apenas com as column_names pedidas (se existirem)
                self.data = {}
                for col in column_names:
                    if col in all_data:
                        self.data[col] = all_data[col]
                    else:
                        # se coluna pedida não estiver nos parsed names, cria array de NaNs para manter compatibilidade
                        self.data[col] = np.full(arrT.shape[1], np.nan)

                # guardar mapping de colunas detectadas (compatibilidade)
                # atualiza self.columns com parsed_colnames (se desejar)
                for idx, nm in enumerate(parsed_colnames):
                    if nm not in self.columns:
                        self.columns[nm] = idx

            else:
                # --- caso normal (history.data) : mantêm comportamento original com skiprows=6 ---
                data = np.loadtxt(self.filename, skiprows = 6,
                                  usecols = tuple([self.columns[k] for k in column_names]), unpack = True)
                self.data = {}
                if len(data.shape) > 1:
                    for i, column in enumerate(column_names):
                        self.data[column] = data[i]
                else:
                    self.data[column_names[0]] = data

        # --- manutenção da lógica original de limpeza / subsampling ---
        # clean redos
        if clean_data and "model_number" in self.columns and len(self.data.get("model_number", [])) > 1:
            model_number = self.data["model_number"]
            mask = np.zeros(len(model_number))
            max_model_number = model_number[-1]
            for i in range(len(model_number)-2, -1, -1):
                if model_number[i] >= max_model_number:
                    mask[i] = 1
                else:
                    max_model_number = model_number[i]
            if sum(mask) > 0:
                for column in column_names:
                    if column in self.data:
                        self.data[column] = ma.masked_array(self.data[column], mask=mask).compressed()

        # subsample points
        if sample_every_n > 1 and "model_number" in self.columns and len(self.data.get("model_number", [])) > 2:
            model_number = self.data["model_number"]
            mask = np.zeros(len(model_number))
            for i in range(1, len(model_number)-1):
                if (i+1) % sample_every_n != 0:
                    mask[i] = 1
            if sum(mask) > 0:
                for column in column_names:
                    if column in self.data:
                        self.data[column] = ma.masked_array(self.data[column], mask=mask).compressed()

        # count number of points (first available column)
        first_key = None
        for k in self.read_columns:
            if k in self.data:
                first_key = k
                break
        if first_key is None:
            self.num_points = 0
        else:
            self.num_points = len(self.data[first_key])

    def get(self,key):
        return self.data[key]

    def save_as_hdf5(self, filename, header_str_dtype="S28", data_str_dtype="S40", compression_opts=4):
        f = h5py.File(filename, "w")
        dset_header_names = f.create_dataset("header_names", (len(self.header),), dtype=header_str_dtype)
        dset_header_vals = f.create_dataset("header_vals", (len(self.header),), dtype="d")
        for key in self.header:
            dset_header_names[self.header_num[key]] = np.string_(key)
            dset_header_vals[self.header_num[key]] = self.header[key]
        dset_column_names = f.create_dataset("data_names", (len(self.read_columns),), dtype=data_str_dtype)
        dset_column_vals = f.create_dataset("data_vals", (self.num_points,len(self.read_columns)), dtype="d",
                compression='gzip',compression_opts=compression_opts)
        for k, key in enumerate(self.read_columns):
            dset_column_names[k] = np.string_(key)
            dset_column_vals[:,k] = self.data[key]
        f.close()

    #creates a mesa look-alike output file
    #prints all integers as doubles
    #not the most efficient code but I don't care
    def save_as_ascii(self, filename, header_str_format="{0:>28}", header_double_format="{0:>28.16e}",
            data_str_format="{0:>40}", data_double_format="{0:>40.16e}"):
        f = open(filename, "w")
        for i in range(len(list(self.header))):
            f.write(header_str_format.format(i+1))
        f.write("\n")
        #create an ordered list of keys
        header_keys = []
        for i in range(len(list(self.header))):
            for key in self.header:
                if self.header_num[key] == i:
                    header_keys.append(key)
                    break
        for i, key in enumerate(header_keys):
            f.write(header_str_format.format(key))
        f.write("\n")
        for i, key in enumerate(header_keys):
            f.write(header_double_format.format(self.header[key]))
        f.write("\n")
        f.write("\n")

        for i in range(len(list(self.read_columns))):
            f.write(data_str_format.format(i+1))
        f.write("\n")

        for i, key in enumerate(self.read_columns):
            f.write(data_str_format.format(key))
        for k in range(self.num_points):
            f.write("\n")
            for i, key in enumerate(self.read_columns):
                f.write(data_double_format.format(self.data[key][k]))

        f.close()



#reads the profiles.index files in the folders specified by the logs_dirs array and returns
#an array containing paths to the individual profile files, after cleaning up redos and backups
def get_profile_paths(logs_dirs = ["LOGS"]):
    profile_paths = []
    for log_dir in logs_dirs:
        print(log_dir, logs_dirs)
        model_number, paths = np.loadtxt(log_dir+"/profiles.index", skiprows = 1, usecols = (0,2), unpack = True)
        mask = np.zeros(len(paths))
        max_model_number = model_number[-1]
        #last entry is valid, start from there and remove repeats
        for i in range(len(model_number)-2,-1,-1):
            if model_number[i] >= max_model_number:
                mask[i] = 1
            else:
                max_model_number = model_number[i]

        if sum(mask) > 0:
            paths = ma.masked_array(paths, mask=mask).compressed()
        profile_paths.extend([log_dir+"/profile"+str(int(i))+".data" for i in paths])
    return profile_paths

