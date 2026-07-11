#!/usr/bin/env python3
"""
Legacy transformation helper for the public stellar-analysis notebook.
Aplica para TODAS as figuras:
  1. Fontes 14pt (rótulos, eixos, legendas)
  2. major_label_text_font_size onde faltava
  3. Separador decimal vírgula (norma portuguesa)
  4. Exportação como PDF
  5. Matplotlib: fontes 14pt + savefig .pdf
"""

import json
import re
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from stellar_rbef.paths import NOTEBOOKS_DIR  # noqa: E402

INPUT = NOTEBOOKS_DIR / "stellar_structure_evolution_analysis.ipynb"
OUTPUT = PROJECT_ROOT / "local_validation" / "stellar_structure_evolution_analysis_rbef.ipynb"


# ═══════════════════════════════════════════════════════════════════════════════
# ETAPA 1 – FONTES BOKEH: substituição simples por regex em TODO o source
# ═══════════════════════════════════════════════════════════════════════════════

def apply_font_sizes(src: str) -> str:
    """Garante 14pt em TODOS os atributos de fonte Bokeh."""

    # axis_label_text_font_size (qualquer valor → "14pt")
    src = re.sub(
        r'(\.(x|y)axis\.axis_label_text_font_size\s*=\s*)["\'][^"\']*["\']',
        r'\1"14pt"', src)

    # major_label_text_font_size (qualquer valor → "14pt")
    src = re.sub(
        r'(\.(x|y)axis\.major_label_text_font_size\s*=\s*)["\'][^"\']*["\']',
        r'\1"14pt"', src)

    # legend.label_text_font_size (qualquer valor → "14pt")
    src = re.sub(
        r'(\.legend\.label_text_font_size\s*=\s*)["\'][^"\']*["\']',
        r'\1"14pt"', src)

    # text_font_size em Label() e anotações (qualquer valor → "14pt")
    src = re.sub(
        r'(\btext_font_size\s*=\s*)["\'][^"\']*["\']',
        r'\1"14pt"', src)

    return src


# ═══════════════════════════════════════════════════════════════════════════════
# ETAPA 2 – Injeção de major_label_text_font_size onde faltava
#           + FuncTickFormatter (separador decimal vírgula)
# Processamento em 2 passes para garantir que o FuncTickFormatter
# também aparece após linhas injetadas pelo 1º pass
# ═══════════════════════════════════════════════════════════════════════════════

def inject_settings(src: str) -> str:
    """
    PASS 1: após yaxis.axis_label_text_font_size="14pt", se os próximos 8 linhas
            não tiverem major_label, injeta major_label para x e y.
    PASS 2: após yaxis.major_label_text_font_size="14pt", se os próximos 8 linhas
            não tiverem .formatter, injeta FuncTickFormatter para x e y.
    """

    # ── PASS 1 ──────────────────────────────────────────────────────────────
    lines = src.split('\n')
    result: list[str] = []

    for i, line in enumerate(lines):
        result.append(line)

        m = re.match(r'([ \t]*)(\w+)\.yaxis\.axis_label_text_font_size\s*=\s*"14pt"', line)
        if not m:
            continue

        indent, var = m.group(1), m.group(2)
        lookahead = lines[i+1 : min(i+9, len(lines))]
        already = any(re.search(rf'\b{re.escape(var)}\.(x|y)axis\.major_label_text_font_size', l)
                      for l in lookahead)

        if not already:
            result.append(f'{indent}    # Números dos eixos')
            result.append(f'{indent}{var}.xaxis.major_label_text_font_size = "14pt"')
            result.append(f'{indent}{var}.yaxis.major_label_text_font_size = "14pt"')

    src = '\n'.join(result)

    # ── PASS 2 ──────────────────────────────────────────────────────────────
    lines = src.split('\n')
    result = []

    for i, line in enumerate(lines):
        result.append(line)

        m = re.match(r'([ \t]*)(\w+)\.yaxis\.major_label_text_font_size\s*=\s*"14pt"', line)
        if not m:
            continue

        indent, var = m.group(1), m.group(2)
        lookahead = lines[i+1 : min(i+9, len(lines))]
        already = any(re.search(rf'\b{re.escape(var)}\.(x|y)axis\.formatter', l)
                      for l in lookahead)

        if not already:
            fmt_code = r"return tick.toString().replace('.', ',');"
            result.append(f'{indent}# Separador decimal — norma portuguesa (RBEF)')
            result.append(f'{indent}{var}.xaxis.formatter = FuncTickFormatter(code="{fmt_code}")')
            result.append(f'{indent}{var}.yaxis.formatter = FuncTickFormatter(code="{fmt_code}")')

    return '\n'.join(result)


# ═══════════════════════════════════════════════════════════════════════════════
# ETAPA 3 – Vírgula em major_label_overrides (valores string com ponto decimal)
# ═══════════════════════════════════════════════════════════════════════════════

def fix_overrides_commas(src: str) -> str:
    """Substitui '.' por ',' em strings dentro de major_label_overrides."""

    lines = src.split('\n')
    result: list[str] = []
    in_override = False
    depth = 0

    for line in lines:
        if 'major_label_overrides' in line:
            in_override = True
            depth = line.count('{') - line.count('}')
            # Substitui strings com ponto decimal nesta linha
            line = re.sub(r"'(\d+)\.(\d+)'", r"'\1,\2'", line)
            if depth <= 0:
                in_override = False
        elif in_override:
            depth += line.count('{') - line.count('}')
            line = re.sub(r"'(\d+)\.(\d+)'", r"'\1,\2'", line)
            if depth <= 0:
                in_override = False

        result.append(line)

    src = '\n'.join(result)

    # Dict comprehensions: {t: str(t) for t in x_ticks} → str(t).replace('.', ',')
    src = re.sub(
        r"(major_label_overrides\s*=\s*\{[^}]*:\s*str\()(\w+)(\))",
        r"\1\2).replace('.', ',')",
        src
    )

    return src


# ═══════════════════════════════════════════════════════════════════════════════
# ETAPA 4 – Exportação PDF para figuras Bokeh
# Detecta padrões:  output_file("xxx.html") + show/save(var)
#                   save(var, filename="xxx.html")
# ═══════════════════════════════════════════════════════════════════════════════

_PDF_BLOCK = '''\
# ── Export PDF (requer: pip install selenium pillow + chromedriver) ──────────
try:
    from bokeh.io import export_png as _exp_png
    from PIL import Image as _PIL
    _exp_png({var}, filename="{base}.png")
    _PIL.open("{base}.png").save("{base}.pdf", "PDF", resolution=300)
    print("✅ PDF exportado: {base}.pdf")
except Exception as _err:
    print(f"ℹ️  PDF requer selenium+pillow: {{_err}}")
'''


def inject_pdf_export(src: str) -> str:
    """Adiciona bloco de exportação PDF após cada show/save de figura Bokeh."""

    if 'output_file(' not in src and 'save(' not in src:
        return src

    def make_block(m):
        output_line = m.group(1)     # "output_file(...)\n"  (pode estar vazia)
        call_line   = m.group(2)     # "show(var)" ou "save(var)"
        func        = m.group(3)     # "show" ou "save"
        var         = m.group(4)     # nome da variável

        # Extrai nome-base do arquivo a partir de output_file() ou save(..., filename=...)
        fn_m = re.search(r'''['"]([\w/.-]+?)\.html['"]''', output_line + call_line)
        if fn_m:
            base = fn_m.group(1)
        else:
            base = 'figura'

        block = _PDF_BLOCK.format(var=var, base=base)
        return output_line + call_line + '\n' + block + '\n'

    # Pattern A: output_file("x.html")\nshow(var)  ou  save(var)
    src = re.sub(
        r'(output_file\([^\n]*\n)(show|save)\((\w+)\)',
        make_block,
        src
    )

    # Pattern B: save(var, filename="x.html") sem output_file prévio
    def make_block_save(m):
        call_line = m.group(0) + '\n'
        var       = m.group(1)
        fn_m      = re.search(r'''filename\s*=\s*['"]([\w/.-]+?)\.html['"]''', call_line)
        base      = fn_m.group(1) if fn_m else 'figura'
        return call_line + _PDF_BLOCK.format(var=var, base=base) + '\n'

    src = re.sub(
        r'save\((\w+)\s*,\s*filename\s*=\s*[^)]+\)',
        make_block_save,
        src
    )

    return src


# ═══════════════════════════════════════════════════════════════════════════════
# ETAPA 5 – Matplotlib: fonte 14, savefig → PDF, FuncFormatter vírgula
# ═══════════════════════════════════════════════════════════════════════════════

_MPL_COMMA_HELPER = '''\
# Formatador vírgula decimal (RBEF) — para usar: ax.xaxis.set_major_formatter(_comma_mpl)
from matplotlib.ticker import FuncFormatter as _FuncFormatter
_comma_mpl = _FuncFormatter(lambda x, p: f'{x:g}'.replace('.', ','))
'''

def fix_matplotlib(src: str) -> str:
    if 'matplotlib' not in src and 'plt.' not in src:
        return src

    # Fonte global
    src = re.sub(r"(rcParams\['font\.size'\]\s*=\s*)\d+", r'\g<1>14', src)
    src = re.sub(r"(rcParams\[\"font\.size\"\]\s*=\s*)\d+", r'\g<1>14', src)

    # PNG → PDF em savefig
    src = re.sub(
        r"(plt\.savefig\(['\"])([^'\"]+?)\.png(['\"])",
        r'\g<1>\g<2>.pdf\g<3>',
        src
    )

    # Adicionar bbox_inches e dpi onde faltam
    def enhance_savefig(m):
        call = m.group(0).rstrip(')')
        if 'bbox_inches' not in call and 'dpi' not in call:
            return call + ", bbox_inches='tight', dpi=300)"
        elif 'dpi' not in call:
            return call + ', dpi=300)'
        elif 'bbox_inches' not in call:
            return call + ", bbox_inches='tight')"
        return m.group(0)

    src = re.sub(r"plt\.savefig\([^)]+\)", enhance_savefig, src)

    # Injetar helper de vírgula após rcParams['font.size'] = 14
    if '_comma_mpl' not in src and ('savefig' in src or 'plt.show' in src):
        src = re.sub(
            r"(rcParams\['font\.size'\]\s*=\s*14[ \t]*\n)",
            r'\1' + _MPL_COMMA_HELPER,
            src,
            count=1
        )

    return src


# ═══════════════════════════════════════════════════════════════════════════════
# ETAPA 6 – Garantir que FuncTickFormatter esteja importado em cada célula Bokeh
# ═══════════════════════════════════════════════════════════════════════════════

def ensure_funckformatter_import(src: str) -> str:
    """Adiciona FuncTickFormatter ao import bokeh.models se necessário."""

    if 'FuncTickFormatter' not in src:
        return src  # Não usa, não precisa

    if re.search(r'from bokeh\.models import[^\n]*FuncTickFormatter', src):
        return src  # Já importado

    # Tentar adicionar na linha de import existente
    new_src = re.sub(
        r'(from bokeh\.models import\s+)([^\n]+)',
        lambda m: m.group(0).rstrip() + ', FuncTickFormatter',
        src,
        count=1
    )

    if new_src != src:
        return new_src

    # Não havia import de bokeh.models — adicionar linha nova antes do primeiro "from bokeh"
    new_src = re.sub(
        r'(from bokeh)',
        r'from bokeh.models import FuncTickFormatter\nfrom bokeh',
        src,
        count=1
    )

    return new_src


# ═══════════════════════════════════════════════════════════════════════════════
# PIPELINE PRINCIPAL
# ═══════════════════════════════════════════════════════════════════════════════

def transform(src: str) -> str:
    src = apply_font_sizes(src)
    src = inject_settings(src)        # major_label + FuncTickFormatter (2 passes)
    src = fix_overrides_commas(src)
    src = inject_pdf_export(src)
    src = fix_matplotlib(src)
    src = ensure_funckformatter_import(src)
    return src


def src_to_list(src: str) -> list:
    """Converte string de source de volta ao formato de lista do notebook."""
    lines = src.split('\n')
    result = []
    for i, line in enumerate(lines):
        if i < len(lines) - 1:
            result.append(line + '\n')
        else:
            if line:
                result.append(line)
    return result


def main():
    print(f'📖 Lendo: {INPUT}')
    with open(INPUT, 'r', encoding='utf-8') as f:
        nb = json.load(f)

    n_cells = len(nb['cells'])
    n_code  = sum(1 for c in nb['cells'] if c['cell_type'] == 'code')
    print(f'   {n_cells} células | {n_code} de código')

    modified = 0
    for cell in nb['cells']:
        if cell['cell_type'] != 'code':
            continue
        src_orig = ''.join(cell['source'])
        if not src_orig.strip():
            continue

        src_new = transform(src_orig)
        if src_new != src_orig:
            cell['source'] = src_to_list(src_new)
            modified += 1

    print(f'✏️  {modified} células modificadas')

    print(f'💾 Salvando: {OUTPUT}')
    with open(OUTPUT, 'w', encoding='utf-8') as f:
        json.dump(nb, f, ensure_ascii=False, indent=1)

    print('✅ Pronto!')


if __name__ == '__main__':
    main()
