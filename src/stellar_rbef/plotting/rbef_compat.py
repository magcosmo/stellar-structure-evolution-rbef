# ============================================================
import sys, types, os, re
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from matplotlib import cm, colors as mcolors

def _pt(v):
    try:
        s = str(v)
        return float(s[:-2]) if s.endswith("pt") else float(s)
    except Exception:
        return 14.0

def _normalize_mathtext(s):
    if s is None:
        return ""
    s = str(s)
    return s.replace("$$", "$")

def _hex_list(name, n):
    cmap = matplotlib.colormaps[name].resampled(n)
    return [mcolors.to_hex(cmap(i)) for i in range(n)]

Category10_10 = _hex_list("tab10", 10)
Category10_3 = Category10_10[:3]
Category10_4 = Category10_10[:4]
Category10_6 = Category10_10[:6]
Category10 = {3: Category10_3, 4: Category10_4, 6: Category10_6, 10: Category10_10}
Plasma7 = _hex_list("plasma", 7)
Viridis7 = _hex_list("viridis", 7)
Viridis4 = _hex_list("viridis", 4)
Spectral6 = _hex_list("Spectral", 6)

class FixedTicker:
    def __init__(self, ticks):
        self.ticks = list(ticks)

class CustomJSTickFormatter:
    def __init__(self, code=""):
        self.code = code

class HoverTool:
    def __init__(self, tooltips=None, mode=None):
        self.tooltips = tooltips or []
        self.mode = mode

class ColumnDataSource:
    def __init__(self, data=None):
        self.data = data or {}

class Range1d:
    def __init__(self, start=None, end=None):
        self.start = start
        self.end = end

class Label:
    def __init__(self, **kwargs):
        self.__dict__.update(kwargs)

class Span:
    def __init__(self, **kwargs):
        self.__dict__.update(kwargs)

class Div:
    def __init__(self, text="", width=None, height=None, **kwargs):
        self.text = text
        self.width = width
        self.height = height
        self.kwargs = kwargs

class LinearAxis:
    def __init__(self, **kwargs):
        self.__dict__.update(kwargs)

class _AxisSpec:
    def __init__(self):
        self.axis_label = ""
        self.axis_label_text_font_size = "16pt"
        self.axis_label_text_color = None
        self.major_label_text_font_size = "14pt"
        self.major_label_overrides = None
        self.ticker = None
        self.formatter = None
        self.axis_line_color = None

class _AxisProxy:
    def __init__(self):
        object.__setattr__(self, "_spec", _AxisSpec())
    def __getattr__(self, name):
        return getattr(self._spec, name)
    def __setattr__(self, name, value):
        setattr(self._spec, name, value)
    def __iter__(self):
        return iter([self._spec])

class _AxisCollection:
    def __init__(self, proxy):
        object.__setattr__(self, "_proxy", proxy)
    def __getattr__(self, name):
        return getattr(self._proxy._spec, name)
    def __setattr__(self, name, value):
        setattr(self._proxy._spec, name, value)
    def __iter__(self):
        return iter([self._proxy._spec])

class _GridSpec:
    def __init__(self):
        self.grid_line_color = "white"
        self.grid_line_alpha = 0.8

class _LegendSpec:
    def __init__(self):
        self.location = "best"
        self.label_text_font_size = "14pt"
        self.background_fill_alpha = 0.8
        self.border_line_alpha = 0.0
        self.click_policy = None

class _TitleSpec:
    def __init__(self, text=""):
        self.text = text or ""
        self.text_font_size = "14pt"
        self.align = "center"

def _fmt_tick(v):
    try:
        fv = float(v)
        if abs(fv - round(fv)) < 1e-12:
            return str(int(round(fv)))
        return f"{fv:g}".replace(".", ",")
    except Exception:
        return str(v)


def _mass_display_label(value):
    """
    Formata rótulos de massa como 0,5 M⊙, 1,0 M⊙, 25,0 M⊙.
    Aceita floats, ints e strings como '0,5M☉' / '1,0 M⊙'.
    """
    try:
        s = str(value).strip()
        m = re.search(r'([-+]?\d+(?:\.\d+)?)', s)
        if m:
            num = float(m.group(1))
        else:
            num = float(value)
        return f"{num:.1f}".replace(".", ",") + " M⊙"
    except Exception:
        return str(value).replace(".", ",")


def _comma_formatter():
    return FuncFormatter(lambda x, pos: _fmt_tick(x))

from matplotlib.ticker import AutoMinorLocator, LogLocator


def _rbef_minor_locator(axis, scale):
    """Minor ticks: AutoMinorLocator on linear axes; on log axes 2-9 per decade,
    or one tick per decade when major ticks are more than one decade apart."""
    if scale == "log":
        locs = [v for v in axis.get_majorticklocs() if v > 0]
        stride = 1
        if len(locs) >= 2:
            stride = max(1, int(round(abs(np.log10(locs[1]) - np.log10(locs[0])))))
        axis.set_minor_locator(LogLocator(base=10, subs=(1.0,) if stride > 1 else "auto", numticks=999))
    else:
        axis.set_minor_locator(AutoMinorLocator())


def _rbef_box_ticks(ax, secondary=None):
    """Closed box: major and minor ticks on the four sides of the axes."""
    secondary = secondary or {}
    _rbef_minor_locator(ax.xaxis, ax.get_xscale())
    _rbef_minor_locator(ax.yaxis, ax.get_yscale())
    ax.tick_params(which="both", top=True, right=not secondary)
    for sec in secondary.values():
        _rbef_minor_locator(sec.yaxis, sec.get_yscale())
        sec.tick_params(which="both", right=True)
        sec.yaxis.set_major_formatter(_comma_formatter())


class RBefFigure:
    def __init__(self, width=500, height=400, title="", x_axis_label="", y_axis_label="", x_axis_type=None, y_axis_type=None, tools=None, toolbar_location=None, **kwargs):
        self.width = width
        self.height = height
        self._figsize = (max(width, 1)/100, max(height, 1)/100)
        self.x_axis_type = x_axis_type
        self.y_axis_type = y_axis_type
        self.tools = tools
        self.toolbar_location = toolbar_location
        self.xaxis = _AxisCollection(_AxisProxy())
        self.yaxis = _AxisCollection(_AxisProxy())
        self.grid = _GridSpec()
        self.legend = _LegendSpec()
        self.title = _TitleSpec(title)
        self.background_fill_color = "white"
        self.border_fill_color = "white"
        self.axis = types.SimpleNamespace(axis_line_color=None)
        self.outline_line_color = None
        self.outline_line_width = None
        self.extra_y_ranges = {}
        self._artists = []
        self._layouts = []
        self._hover_tools = []
        self._secondary_axes = {}
        self._x_range = None
        self._y_range = None
        if x_axis_label:
            self.xaxis.axis_label = x_axis_label
        if y_axis_label:
            self.yaxis.axis_label = y_axis_label
    @property
    def x_range(self):
        return self._x_range
    @x_range.setter
    def x_range(self, value):
        self._x_range = value
    @property
    def y_range(self):
        return self._y_range
    @y_range.setter
    def y_range(self, value):
        self._y_range = value
    def add_tools(self, *tools):
        self._hover_tools.extend(tools)
    def add_layout(self, obj, side=None):
        self._layouts.append((obj, side))
        if isinstance(obj, LinearAxis):
            name = getattr(obj, "y_range_name", None)
            if name:
                self._secondary_axes[name] = obj
    def _resolve(self, v, source):
        if isinstance(v, str) and source is not None:
            data = source.data if hasattr(source, "data") else source
            return np.asarray(data[v])
        return np.asarray(v)
    def line(self, x, y, source=None, y_range_name=None, **kwargs):
        self._artists.append(("line", x, y, source, y_range_name, kwargs))
    def scatter(self, x, y, source=None, y_range_name=None, **kwargs):
        self._artists.append(("scatter", x, y, source, y_range_name, kwargs))
    def circle(self, x, y, source=None, y_range_name=None, **kwargs):
        self._artists.append(("circle", x, y, source, y_range_name, kwargs))
    def patch(self, x, y, source=None, y_range_name=None, **kwargs):
        self._artists.append(("patch", x, y, source, y_range_name, kwargs))
    def text(self, x, y, text, source=None, **kwargs):
        self._artists.append(("text", x, y, text, source, kwargs))
    def _apply_axis(self, ax, axis_spec, which="x"):
        label = _normalize_mathtext(axis_spec.axis_label)
        if which == "x":
            if label:
                kw = {"fontsize": _pt(axis_spec.axis_label_text_font_size)}
                if axis_spec.axis_label_text_color is not None:
                    kw["color"] = axis_spec.axis_label_text_color
                ax.set_xlabel(label, **kw)
            ax.tick_params(axis="x", labelsize=_pt(axis_spec.major_label_text_font_size))
            if self.x_axis_type == "log":
                ax.set_xscale("log")
            if axis_spec.ticker is not None:
                ticks = axis_spec.ticker.ticks if hasattr(axis_spec.ticker, "ticks") else list(axis_spec.ticker)
                ax.set_xticks(ticks)
                if axis_spec.major_label_overrides:
                    ax.set_xticklabels([axis_spec.major_label_overrides.get(t, _fmt_tick(t)) for t in ticks])
                else:
                    ax.xaxis.set_major_formatter(_comma_formatter())
            else:
                ax.xaxis.set_major_formatter(_comma_formatter())
        else:
            if label:
                kw = {"fontsize": _pt(axis_spec.axis_label_text_font_size)}
                if axis_spec.axis_label_text_color is not None:
                    kw["color"] = axis_spec.axis_label_text_color
                ax.set_ylabel(label, **kw)
            ax.tick_params(axis="y", labelsize=_pt(axis_spec.major_label_text_font_size))
            if self.y_axis_type == "log":
                ax.set_yscale("log")
            if axis_spec.ticker is not None:
                ticks = axis_spec.ticker.ticks if hasattr(axis_spec.ticker, "ticks") else list(axis_spec.ticker)
                ax.set_yticks(ticks)
                if axis_spec.major_label_overrides:
                    ax.set_yticklabels([axis_spec.major_label_overrides.get(t, _fmt_tick(t)) for t in ticks])
                else:
                    ax.yaxis.set_major_formatter(_comma_formatter())
            else:
                ax.yaxis.set_major_formatter(_comma_formatter())
    def _apply_style(self, ax):
        ax.set_facecolor(self.background_fill_color)
        ax.figure.set_facecolor(self.border_fill_color)
        ax.grid(True, color=self.grid.grid_line_color, alpha=self.grid.grid_line_alpha)
        if self.axis.axis_line_color:
            for sp in ax.spines.values():
                sp.set_color(self.axis.axis_line_color)
        if self.outline_line_color:
            for sp in ax.spines.values():
                sp.set_color(self.outline_line_color)
        if self.outline_line_width:
            for sp in ax.spines.values():
                sp.set_linewidth(self.outline_line_width)
        if self.title.text:
            ax.set_title(_normalize_mathtext(self.title.text), fontsize=_pt(self.title.text_font_size), loc=self.title.align)
        if self._x_range is not None:
            ax.set_xlim(getattr(self._x_range, "start", None), getattr(self._x_range, "end", None))
        if self._y_range is not None:
            ax.set_ylim(getattr(self._y_range, "start", None), getattr(self._y_range, "end", None))
    def render(self, ax=None):
        if ax is None:
            fig, ax = plt.subplots(figsize=self._figsize)
        else:
            fig = ax.figure
        self._apply_style(ax)
        secondary = {}
        for name, spec in self._secondary_axes.items():
            secondary[name] = ax.twinx()
            if hasattr(spec, "axis_label") and spec.axis_label:
                kw = {"fontsize": _pt(getattr(spec, "axis_label_text_font_size", "14pt"))}
                if getattr(spec, "axis_label_text_color", None) is not None:
                    kw["color"] = getattr(spec, "axis_label_text_color", None)
                secondary[name].set_ylabel(_normalize_mathtext(spec.axis_label), **kw)
            if getattr(spec, "y_range_name", None) in self.extra_y_ranges:
                rng = self.extra_y_ranges[spec.y_range_name]
                secondary[name].set_ylim(rng.start, rng.end)
        for art in self._artists:
            kind = art[0]
            if kind in {"line", "scatter", "circle", "patch"}:
                _, x, y, source, y_range_name, kwargs = art
                xx = self._resolve(x, source)
                yy = self._resolve(y, source)
                target = secondary.get(y_range_name, ax)
                label = kwargs.get("legend_label")
                color = kwargs.get("color")
                alpha = kwargs.get("alpha")
                if kind == "line":
                    target.plot(xx, yy, linewidth=kwargs.get("line_width", kwargs.get("linewidth", 1.5)), color=color, alpha=alpha, label=label)
                elif kind in {"scatter", "circle"}:
                    size = kwargs.get("size", 20)
                    target.scatter(xx, yy, s=size*size if isinstance(size, (int, float)) else 20, color=color, alpha=alpha, label=label)
                elif kind == "patch":
                    target.fill(xx, yy, color=color, alpha=alpha, label=label)
            elif kind == "text":
                _, x, y, texts, source, kwargs = art
                xx = self._resolve(x, source)
                yy = self._resolve(y, source)
                txt = texts[0] if isinstance(texts, (list, tuple, np.ndarray)) and len(texts) else texts
                ax.text(float(np.asarray(xx)[0]), float(np.asarray(yy)[0]), _normalize_mathtext(txt), fontsize=_pt(kwargs.get("text_font_size", "14pt")), ha=kwargs.get("text_align", "center"), va=kwargs.get("text_baseline", "center"), transform=ax.transData)
        for obj, side in self._layouts:
            if isinstance(obj, Label):
                x = getattr(obj, "x", 0); y = getattr(obj, "y", 0)
                xu = getattr(obj, "x_units", "data"); yu = getattr(obj, "y_units", "data")
                txt = _normalize_mathtext(getattr(obj, "text", ""))
                fs = _pt(getattr(obj, "text_font_size", "14pt"))
                color = getattr(obj, "text_color", "black")
                bbox = None
                if getattr(obj, "background_fill_color", None):
                    bbox = dict(boxstyle="round,pad=0.2", facecolor=getattr(obj, "background_fill_color", "white"), alpha=getattr(obj, "background_fill_alpha", 0.8), edgecolor=getattr(obj, "border_line_color", "none"), linewidth=getattr(obj, "border_line_width", 0))
                transform = ax.transData
                if xu == "screen" or yu == "screen":
                    x = float(x)/self.width
                    y = float(y)/self.height
                    transform = ax.transAxes
                kw = {"fontsize": fs, "ha": getattr(obj, "text_align", "center"), "va": getattr(obj, "text_baseline", "center"), "transform": transform}
                if color is not None:
                    kw["color"] = color
                if bbox is not None:
                    kw["bbox"] = bbox
                ax.text(x, y, txt, **kw)
            elif isinstance(obj, Span):
                loc = getattr(obj, "location", 0)
                dim = getattr(obj, "dimension", "height")
                color = getattr(obj, "line_color", "gray")
                lw = getattr(obj, "line_width", 1)
                ls = getattr(obj, "line_dash", "solid")
                alpha = getattr(obj, "line_alpha", 1.0)
                if dim == "height":
                    ax.axvline(loc, color=color, linewidth=lw, linestyle=ls, alpha=alpha)
                else:
                    ax.axhline(loc, color=color, linewidth=lw, linestyle=ls, alpha=alpha)
        self._apply_axis(ax, self.xaxis._proxy._spec, "x")
        self._apply_axis(ax, self.yaxis._proxy._spec, "y")
        _rbef_box_ticks(ax, secondary)
        # draw a legend only when some series has a label (an empty legend box is not drawn)
        _handles, _labels = ax.get_legend_handles_labels()
        leg = ax.legend(loc="best") if _handles else None
        if leg:
            for t in leg.get_texts():
                t.set_fontsize(_pt(self.legend.label_text_font_size))
            try:
                leg.get_frame().set_alpha(self.legend.background_fill_alpha)
            except Exception:
                pass
            locmap = {"bottom_left":"lower left","top_left":"upper left","bottom_right":"lower right","top_right":"upper right","center":"center"}
            try:
                leg.set_loc(locmap.get(self.legend.location, self.legend.location))
            except Exception:
                pass
        return fig, ax

class _LayoutBase:
    def render(self):
        raise NotImplementedError

class GridLayout(_LayoutBase):
    def __init__(self, items, ncols=None, width=None, height=None, toolbar_location=None):
        self.items = items
        self.ncols = ncols
        self.width = width
        self.height = height
        self.toolbar_location = toolbar_location

    def render(self):

        # --------------------------------------------
        # Organiza os itens em linhas
        # --------------------------------------------
        if self.items and isinstance(self.items[0], (list, tuple)):
            rows = self.items
        else:
            ncols = self.ncols or len(self.items)
            rows = [
                self.items[i:i+ncols]
                for i in range(0, len(self.items), ncols)
            ]

        nrows = len(rows)
        ncols = max(len(r) for r in rows)

        fig, axes = plt.subplots(
            nrows,
            ncols,
            figsize=(
                (self.width or 500*ncols)/100,
                (self.height or 400*nrows)/100
            )
        )

        # ============================================================
        # CORREÇÃO: garante que axes seja SEMPRE uma matriz (nrows,ncols)
        # ============================================================

        if nrows == 1 and ncols == 1:
            axes = np.array([[axes]])

        elif nrows == 1:
            axes = axes.reshape(1, ncols)

        elif ncols == 1:
            axes = axes.reshape(nrows, 1)

        # ============================================================

        for i in range(nrows):
            for j in range(ncols):

                ax = axes[i, j]

                if j < len(rows[i]):
                    item = rows[i][j]

                    if isinstance(item, RBefFigure):
                        item.render(ax=ax)

                    elif isinstance(item, Div):
                        ax.axis("off")
                        ax.text(
                            0.5,
                            0.5,
                            re.sub(r"<[^>]+>", " ", item.text),
                            ha="center",
                            va="center",
                            transform=ax.transAxes
                        )
                else:
                    ax.axis("off")

        fig.tight_layout()

        return fig

class ColumnLayout(_LayoutBase):
    def __init__(self, items):
        self.items = list(items)
    def render(self):
        if len(self.items) == 2 and isinstance(self.items[0], Div) and isinstance(self.items[1], GridLayout):
            title, grid = self.items
            rows = grid.items if (grid.items and isinstance(grid.items[0], (list, tuple))) else [grid.items]
            nrows = len(rows)
            ncols = max(len(r) for r in rows)
            fig = plt.figure(figsize=((grid.width or 500*ncols)/100, (grid.height or 400*nrows)/100 + 1.5))
            gs = fig.add_gridspec(2, 1, height_ratios=[0.35, 1.0])
            ax_t = fig.add_subplot(gs[0]); ax_t.axis("off")
            txt = re.sub(r"<[^>]+>", "\n", title.text)
            txt = re.sub(r"\n+", "\n", txt).strip()
            ax_t.text(0.5, 0.5, txt, ha="center", va="center", fontsize=14)
            inner = gs[1].subgridspec(nrows, ncols)
            axes = np.empty((nrows, ncols), dtype=object)
            for i in range(nrows):
                for j in range(ncols):
                    axes[i, j] = fig.add_subplot(inner[i, j])
                    if j < len(rows[i]):
                        item = rows[i][j]
                        if isinstance(item, RBefFigure):
                            item.render(ax=axes[i, j])
                        elif isinstance(item, Div):
                            axes[i, j].axis("off")
            fig.tight_layout()
            return fig
        fig, axes = plt.subplots(len(self.items), 1, figsize=(6, 4*len(self.items)))
        axes = np.atleast_1d(axes)
        for ax, item in zip(axes, self.items):
            if isinstance(item, RBefFigure):
                item.render(ax=ax)
            elif isinstance(item, Div):
                ax.axis("off")
                ax.text(0.5, 0.5, re.sub(r"<[^>]+>", " ", item.text), ha="center", va="center", transform=ax.transAxes)
        fig.tight_layout()
        return fig

_current_output = None
_last_rendered = None

def output_notebook():
    return None

def reset_output():
    global _current_output, _last_rendered
    _current_output = None
    _last_rendered = None

def output_file(filename):
    global _current_output
    _current_output = filename

def _pdf_path():
    if not _current_output:
        return Path("figure.pdf")
    p = Path(_current_output)
    return p.with_suffix(".pdf") if p.suffix else p.with_name(p.name + ".pdf")

def _save(fig, path):
    path = Path(path)
    fig.savefig(path, dpi=300, bbox_inches="tight")
    return path

def show(obj):
    global _last_rendered
    if isinstance(obj, _LayoutBase):
        fig = obj.render()
    elif isinstance(obj, RBefFigure):
        fig, _ = obj.render()
    else:
        fig = obj
    _last_rendered = fig
    if _current_output:
        _save(fig, _pdf_path())
    plt.close(fig)
    return fig

def save(obj=None, filename=None):
    global _last_rendered
    if obj is None:
        obj = _last_rendered
    if isinstance(obj, _LayoutBase):
        fig = obj.render()
    elif isinstance(obj, RBefFigure):
        fig, _ = obj.render()
    else:
        fig = obj
    _last_rendered = fig
    if filename is not None:
        p = Path(filename)
        if p.suffix.lower() == ".html" or p.suffix == "":
            p = p.with_suffix(".pdf")
        res = _save(fig, p)
        plt.close(fig)
        return res
    if _current_output:
        res = _save(fig, _pdf_path())
        plt.close(fig)
        return res
    plt.close(fig)
    return None

def gridplot(items, ncols=None, width=None, height=None, toolbar_location=None):
    return GridLayout(items, ncols=ncols, width=width, height=height, toolbar_location=toolbar_location)

def column(*items):
    return ColumnLayout(items)

def linear_cmap(*args, **kwargs):
    return None

def figure(**kwargs):
    return RBefFigure(**kwargs)

def rbef_apply_comma_ticks(obj):
    try:
        for ax in getattr(obj, "xaxis", []):
            ax.formatter = CustomJSTickFormatter(code="return tick.toString().replace('.', ',');")
        for ax in getattr(obj, "yaxis", []):
            ax.formatter = CustomJSTickFormatter(code="return tick.toString().replace('.', ',');")
    except Exception:
        pass
    return obj

def rbef_export_html_to_pdf(html_filename, pdf_filename=None):
    global _last_rendered
    if _last_rendered is None:
        print(f"INFO: No rendered figure is available for export: {html_filename}")
        return
    if pdf_filename is None:
        pdf_filename = Path(html_filename).with_suffix(".pdf")
    else:
        pdf_filename = Path(pdf_filename)
        if pdf_filename.suffix.lower() == ".html":
            pdf_filename = pdf_filename.with_suffix(".pdf")
    _save(_last_rendered, pdf_filename)
    print(f"OK: PDF exported: {pdf_filename}")

# fake bokeh modules
bokeh = types.ModuleType("bokeh")
plotting = types.ModuleType("bokeh.plotting")
models = types.ModuleType("bokeh.models")
io = types.ModuleType("bokeh.io")
layouts = types.ModuleType("bokeh.layouts")
palettes = types.ModuleType("bokeh.palettes")
transform = types.ModuleType("bokeh.transform")
plotting.figure = figure
plotting.show = show
plotting.output_file = output_file
plotting.output_notebook = output_notebook
plotting.save = save
models.HoverTool = HoverTool
models.ColumnDataSource = ColumnDataSource
models.Range1d = Range1d
models.Label = Label
models.Div = Div
models.Span = Span
models.LinearAxis = LinearAxis
models.FixedTicker = FixedTicker
models.CustomJSTickFormatter = CustomJSTickFormatter
io.output_notebook = output_notebook
io.reset_output = reset_output
io.output_file = output_file
io.show = show
io.save = save
layouts.gridplot = gridplot
layouts.column = column
palettes.Category10_10 = Category10_10
palettes.Category10_3 = Category10_3
palettes.Category10_4 = Category10_4
palettes.Category10_6 = Category10_6
palettes.Category10 = Category10
palettes.Plasma7 = Plasma7
palettes.Viridis7 = Viridis7
palettes.Viridis4 = Viridis4
palettes.Spectral6 = Spectral6
transform.linear_cmap = linear_cmap
bokeh.plotting = plotting
bokeh.models = models
bokeh.io = io
bokeh.layouts = layouts
bokeh.palettes = palettes
bokeh.transform = transform
sys.modules["bokeh"] = bokeh
sys.modules["bokeh.plotting"] = plotting
sys.modules["bokeh.models"] = models
sys.modules["bokeh.io"] = io
sys.modules["bokeh.layouts"] = layouts
sys.modules["bokeh.palettes"] = palettes
sys.modules["bokeh.transform"] = transform
