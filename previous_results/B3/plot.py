import plotly.graph_objects as go
import plotly.io as pio
import numpy as np

from IPython.display import display, HTML
from plotly.colors import DEFAULT_PLOTLY_COLORS

from .base import Data, FitResult, FitResults


pio.templates["my_template"] = pio.templates["simple_white"]
pio.templates["my_template"].update(
    {
        "layout": {
            "font": {"family": "Calibri, sans-serif", "size": 15},
            "showlegend": False,
            "title": {"font": {"size": 17}},
            "xaxis": {"mirror": True, "ticks": "inside"},
            "yaxis": {"mirror": True, "ticks": "inside"},
        }
    }
)
pio.templates.default = "my_template"
# pio.renderers.default = "notebook"  # or "png" if you prefer static

DEFAULT_MARKER_SYMBOLS = [
    "circle",
    "square",
    "diamond",
    "cross",
    "x",
    "triangle-up",
    "triangle-down",
]


def plot_two_figures(fig1: go.Figure, fig2: go.Figure) -> None:
    """
    2つのPlotly図を横に並べて表示する関数。
    """
    html = f"""
    <div style="text-align: left;">
        <div style="display: inline-block; margin-right: 30px;">
            {pio.to_html(fig1, include_plotlyjs="cdn", full_html=False)}
        </div>
        <div style="display: inline-block;">
            {pio.to_html(fig2, include_plotlyjs=False, full_html=False)}
        </div>
    </div>
    """
    display(HTML(html))


def _make_trace_list(
    data: list[Data] | list[FitResult], offset: float, mode: str = "markers"
) -> list[dict]:
    """データから表示用トレースリストを作る関数"""
    return [
        {
            "x": d.V,
            "y": d.g + offset * i,
            "mode": mode,
            "marker": {
                "size": 3,
                "color": DEFAULT_PLOTLY_COLORS[i % len(DEFAULT_PLOTLY_COLORS)],
            },
        }
        for i, d in enumerate(data)
    ]


def make_dIdV_all_figure(
    data: list[Data],
    fit: list[FitResult] | None = None,
    title: str | None = None,
    xrange: tuple[float, float] | None = None,
    yrange: tuple[float, float] | None = None,
    yoffset: float = 1,
) -> go.Figure:
    """
    dIdVの全体図を作成する関数
    この関数は、与えられたデータとオプションのフィット結果を基に、dI/dVの
    全体図を作成します。オフセットを指定することで、プロット間の間隔を調整できます。

    Parameters
    ----------
    data : list[Data]
        プロットするデータのリスト。各データは`Data`型である必要があります。
    fit : list[FitResult] or None, optional
        フィット結果のリスト。各フィット結果は`FitResult`型である必要があります。
        デフォルトはNoneで、フィット結果がない場合はデータのみがプロットされます。
    title : str or None, optional
        グラフのタイトル。HTML形式で指定可能です。デフォルトはNoneで、タイトルは表示されません。
    xrange : tuple[float, float] or None, optional
        横軸の範囲を指定するタプル。デフォルトはNoneで、範囲は自動的に設定されます。
    yrange : tuple[float, float] or None, optional
        縦軸の範囲を指定するタプル。デフォルトはNoneで、範囲は自動的に設定されます。
    yoffset : float, optional
        各プロット間のオフセット値。デフォルトは1。

    Returns
    -------
    go.Figure
        作成されたグラフオブジェクト。

    Notes
    -----
    - フィッティング結果を表示するときには、横軸範囲は(-5, 5)に設定されます。

    Examples
    --------
    >>> fig = make_dIdV_all_figure(data, fit=fit_results, title="Sample Title", offset=1.5)
    >>> fig.show()
    """
    if fit is None:
        traces = _make_trace_list(data, offset=yoffset)
    else:
        traces = _make_trace_list(data, offset=yoffset) + _make_trace_list(
            fit, offset=yoffset, mode="lines"
        )

    topmargin = 10 if title is None else (title.count("<br>") + 1) * 30

    if yrange is None:
        ymin = data[0].g.min()
        ymax = data[-1].g.max() + yoffset * (len(data) - 1)
        yrange = (ymin - 0.05 * (ymax - ymin), ymax + 0.05 * (ymax - ymin))

    if xrange is None:
        xmins, xmaxs = [d.V.min() for d in data], [d.V.max() for d in data]
        xrange = (
            min(xmins) - 0.05 * (max(xmaxs) - min(xmins)),
            max(xmaxs) + 0.05 * (max(xmaxs) - min(xmins)),
        )

    layout = {
        "margin": {"b": 0, "t": topmargin, "r": 50, "l": 10},
        "height": 960,
        "width": 480 if fit is None else 360,
        "title": title,
        "template": "my_template",
        "xaxis": {
            "range": xrange if fit is None else [-5, 5],
            "title": "<i>V</i> (mV)",
        },
        "yaxis": {
            "range": yrange,
            "title": "d<i>I</i>/d<i>V</i> (arb. units)",
        },
        "annotations": [
            {
                "x": 1.01,
                "y": d.g[-1] + yoffset * i,
                "xref": "paper",
                "yref": "y",
                "xanchor": "left",
                "yanchor": "middle",
                "text": f"{d.T.mean():.2f} K",
                "showarrow": False,
            }
            for i, d in enumerate(data)
        ],
    }
    return go.Figure(data=traces, layout=layout)


def make_dIdV_figure(data: Data, result: FitResult, title: str) -> go.Figure:
    """
    dI/dVのフィッティング結果を可視化するためのFigureを作成する関数。

    Parameters
    ----------
    data : Data
        測定データ
    result : FitResult
        フィッティング結果を含むオブジェクト。
    title : str
        図のタイトル。

    Returns
    -------
    go.Figure
        作成されたプロットを含むPlotlyのFigureオブジェクト。
    """
    layout = {
        "margin": {"b": 0, "t": 30, "r": 10, "l": 10},
        "height": 300,
        "width": 460,
        "template": "my_template",
        "title": title,
        "xaxis": {"range": (-5, 5), "title": "<i>V</i> (mV)"},
        "yaxis": {"title": "d<i>I</i>/d<i>V</i> (mS)"},
        "annotations": [
            {
                "x": 0.99,
                "y": 0.01,
                "xref": "paper",
                "yref": "paper",
                "xanchor": "right",
                "yanchor": "bottom",
                "align": "left",
                "text": result.annotation_text(data.T.mean()),
                "showarrow": False,
            }
        ],
    }
    return go.Figure(
        data=[
            {"x": data.V, "y": data.g, "mode": "markers"},
            {"x": result.V, "y": result.g, "mode": "lines"},
        ],
        layout=layout,
    )


def _calc_bcs_curve(tc, delta0):
    """BCS理論に基づくギャップの温度依存性の近似式を計算する関数"""
    t = np.linspace(1e-3, tc, 256)
    delta = delta0 * np.tanh(1.74 * np.sqrt(tc / t - 1))
    return t, delta


def make_gap_figure(
    results_list: dict[str, FitResults],
    temperatures: np.ndarray,
    title: str,
    tc: float,
    delta0: float,
) -> go.Figure:
    """
    ギャップの温度依存性を示すFigureを作成します。

    Parameters
    ----------
    results_list : dict[str, FitResults]
        結果の説明をキー、対応するフィッティング結果を値とする辞書。
    title : str
        図のタイトル。
    tc : float, optional
        超伝導転移温度 <i>T</i><sub>c</sub> (K)。デフォルトは7.6。
    delta0 : float, optional
        ギャップのゼロ温度での値 Δ<sub>0</sub> (mV)。デフォルトは1.4。

    Returns
    -------
    go.Figure
        作成されたPlotlyのFigureオブジェクト。
    """
    layout = {
        "margin": {"b": 0, "t": 30, "r": 10, "l": 10},
        "height": 320,
        "width": 400,
        "template": "my_template",
        "showlegend": True,
        "legend": {"x": 0.01, "y": 0.01, "xanchor": "left", "yanchor": "bottom"},
        "title": title,
        "xaxis": {
            "range": [0, 8],
            "title": "<i>T</i> (K)",
        },
        "yaxis": {
            "range": [-0.05, 1.5],
            "title": "Δ (mV)",
        },
    }
    t, delta = _calc_bcs_curve(tc, delta0)
    traces = [
        {
            "x": t,
            "y": delta,
            "mode": "lines",
            "line": {"color": "gray", "width": 1},
            "name": f"BCS (Δ<sub>0</sub> = {delta0:.2f} mV, <i>T</i><sub>c</sub> = {tc:.2f} K)",
        }
    ]

    for i, (name, results) in enumerate(results_list.items()):
        traces.append(
            {
                "x": temperatures,
                "y": results.delta(),
                "name": name,
                "mode": "markers",
                "marker": {
                    "color": DEFAULT_PLOTLY_COLORS[i % len(DEFAULT_PLOTLY_COLORS)],
                    "size": 8,
                    "symbol": DEFAULT_MARKER_SYMBOLS[i % len(DEFAULT_MARKER_SYMBOLS)],
                },
                "error_y": {
                    "type": "data",
                    "array": results.delta(sigma=True),
                    "visible": True,
                    "thickness": 1,
                    "width": 3,
                },
            }
        )
    return go.Figure(data=list(reversed(traces)), layout=layout)


def make_gamma_figure(
    results_list: dict[str, FitResults], temperatures: np.ndarray, title: str
) -> go.Figure:
    """
    Γの温度依存性を示すFigureを作成します。

    パラメータ
    ----------
    results_list : dict[str, FitResults]
        各データセットの名前と対応するフィッティング結果を格納した辞書。
    temperatures : np.ndarray
        温度の配列（横軸のデータ）。
    title : str
        図のタイトル。

    戻り値
    -------
    go.Figure
        作成されたPlotlyのFigureオブジェクト。
    """
    layout = {
        "margin": {"b": 0, "t": 30, "r": 10, "l": 10},
        "height": 320,
        "width": 400,
        "template": "my_template",
        "showlegend": True,
        "legend": {"x": 0.01, "y": 0.99, "xanchor": "left", "yanchor": "top"},
        "title": title,
        "xaxis": {
            "range": [0, 8],
            "title": "<i>T</i> (K)",
        },
        "yaxis": {
            "range": [-0.05, 1.5],
            "title": "Γ (mV)",
        },
    }
    traces = []
    for i, (name, results) in enumerate(results_list.items()):
        traces.append(
            {
                "x": temperatures,
                "y": results.gamma(),
                "name": name,
                "mode": "markers",
                "marker": {
                    "color": DEFAULT_PLOTLY_COLORS[i % len(DEFAULT_PLOTLY_COLORS)],
                    "size": 8,
                    "symbol": DEFAULT_MARKER_SYMBOLS[i % len(DEFAULT_MARKER_SYMBOLS)],
                },
                "error_y": {
                    "type": "data",
                    "array": results.gamma(sigma=True),
                    "visible": True,
                    "thickness": 1,
                    "width": 3,
                },
            }
        )
    return go.Figure(data=list(reversed(traces)), layout=layout)
