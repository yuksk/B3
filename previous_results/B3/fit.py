import numpy as np
import scipy.constants as sc

from typing import Callable, Literal

from scipy.integrate import simpson
from scipy.optimize import least_squares, minimize, OptimizeResult
from scipy.optimize._numdiff import approx_derivative
from scipy.special import expit  # シグモイド関数 = 1 / (1 + exp(-x))


from .base import Data, FitResult, FitParameter


DynesLikeFn = Callable[[np.ndarray, float, float, float, float], np.ndarray]
DynesTLikeFn = Callable[[np.ndarray, float, float, float, float, float], np.ndarray]


def _dynes(
    V: np.ndarray, delta: float, gamma: float, amplitude: float, offset: float
) -> np.ndarray:
    """Dynesの式"""
    x = V + gamma * 1j
    return np.abs(np.real(x / np.sqrt(x**2 - delta**2))) * amplitude + offset


def _mitrovic(
    V: np.ndarray, delta0: float, delta2: float, amplitude: float, offset: float
) -> np.ndarray:
    """Mitrovic & Rozemaの式"""
    return (
        np.abs(np.real(V / np.sqrt(V**2 - (delta0 - delta2 * 1j) ** 2))) * amplitude
        + offset
    )


def _thermal_broadening(V: np.ndarray, T: float) -> np.ndarray:
    """
    熱ブロードニングを計算する関数
    以下と等価だが、expitを使うことで(特に高温で)計算が安定する
    f = np.exp(c * V * 1e-3)
    return c * f * (f + 1) ** -2 * 1e-3
    """
    c = sc.e / (sc.k * T)
    f = expit(-(c * V * 1e-3))
    return c * f * (1 - f) * 1e-3  # f' = f(1-f)


def convolve(
    fn1: Callable,
    args1: tuple[float, ...],
    fn2: Callable,
    args2: tuple[float, ...],
    x: np.ndarray,
) -> np.ndarray:
    """
    非等間隔データの畳み込みを計算する関数。

    この関数は、以下の形式の畳み込み積分を計算します:
        u(x) = ∫_{x.min()}^{x.max()} f_1(x') f_2(x - x') dx'
    数値積分にはSimpson法を使用します。

    パラメータ
    ----------
    fn1 : Callable
        畳み込みに使用する最初の関数。
         `fn1(x, *args1)`のように第一引数が独立変数で、残りがパラメータという形であること。
    args1 : tuple of float
        fn1 に渡される追加の引数。
    fn2 : Callable
        畳み込みに使用する2番目の関数。
    args2 : tuple of float
        fn2 に渡される追加の引数。
         `fn2(x, *args2)`のように第一引数が独立変数で、残りがパラメータという形であること。
    x : numpy.ndarray
        畳み込みを計算する独立変数のデータ点。

    戻り値
    ------
    numpy.ndarray
        畳み込み積分の結果を含むnumpy配列。

    例
    ----
    >>> def fn1(x, a):
    ...     return a * x
    >>> def fn2(x, b):
    ...     return np.exp(-b * x**2)
    >>> x = np.linspace(0, 1, 100)
    >>> result = convolve(fn1, (2,), fn2, (0.5,), x)
    >>> print(result)
    """
    xj = np.broadcast_to(x, (x.size, x.size))
    xi = xj.T
    uij = fn1(x, *args1) * fn2(xi - xj, *args2)
    return simpson(uij, x, axis=1)


def _dynesT(
    V: np.ndarray,
    delta: float,
    gamma: float,
    amplitude: float,
    offset: float,
    temperature: float,
) -> np.ndarray:
    """熱ボケを入れたDynesの式"""
    return convolve(
        _dynes,
        (delta, gamma, amplitude, offset),
        _thermal_broadening,
        (temperature,),
        V,
    )


def _mitrovicT(
    V: np.ndarray,
    delta0: float,
    delta2: float,
    amplitude: float,
    offset: float,
    temperature: float,
) -> np.ndarray:
    """Mitrovic & Rozemaの式, 熱ボケを含む"""
    return convolve(
        _mitrovic,
        (delta0, delta2, amplitude, offset),
        _thermal_broadening,
        (temperature,),
        V,
    )


def _residuals_minimize(
    params: list[float], x: np.ndarray, y: np.ndarray, fn: DynesLikeFn
) -> float:
    """フィッティング用の評価関数, minimize用"""
    return np.sum((y - fn(x, *params)) ** 2)


def _residualsT_minimize(
    params: list[float],
    x: np.ndarray,
    y: np.ndarray,
    mask: np.ndarray,
    fn: DynesTLikeFn,
) -> float:
    """
    フィッティング用の評価関数, minimize用
    畳み込み計算には端の効果が出る。そのため、畳み込み計算自体は全範囲で行うが、
    残差評価はmaskで指定された範囲のみで行う
    """
    residuals = y - fn(x, *params)
    return np.sum((residuals[mask] ** 2))


def fit_minimize(
    data: Data,
    p0: list[float],
    mask: np.ndarray | None = None,
    bounds: tuple[tuple[float, float | None], ...] | None = None,
    fitT: Literal["fixed", "variable"] | None = None,
    method: Literal["Nelder-Mead", "L-BFGS-B"] = "Nelder-Mead",
    model: Literal["dynes", "mitrovic"] = "dynes",
    interval: float = 0.05,
    **kwargs,
) -> FitResult:
    """
    minimize関数を用いてデータをフィットする関数。

    Parameters
    ----------
    data : Data
        フィッティング対象のデータを含むオブジェクト。
    p0 : list of float
        初期パラメータのリスト。
    mask : np.ndarray or None, optional
        フィットに使用するデータポイントを指定するブール型配列。
        デフォルトはNoneで、全データを使用。
    bounds : tuple of tuple of (float, float or None), optional
        パラメータの境界条件。デフォルトはNoneで、下限0、上限なし。
    fitT : {"fixed", "variable"} or None, optional
        温度パラメータを固定するか可変にするかを指定します。
        "fixed"の場合は温度を固定し、"variable"の場合は温度を可変にします。
        デフォルトは`None`で、温度を考慮しません。
    method : {"Nelder-Mead", "L-BFGS-B"}, optional
        最適化アルゴリズムの選択。デフォルトは"Nelder-Mead"。
    model : {"dynes", "mitrovic"}, optional
        使用するモデルの選択。デフォルトは"dynes"。
    interval : float, optional
        プロット用のデータ間隔。デフォルトは0.05。
    **kwargs
        scipy.optimize.minimizeに渡される追加のキーワード引数。

    Returns
    -------
    FitResult
        フィッティング結果を含むオブジェクト。

    Raises
    ------
    RuntimeError
        フィッティングが失敗した場合に発生。
    """
    _validate_variables_minimize(fitT, method, model)

    if mask is None:
        mask = np.full_like(data.V, True, dtype=bool)

    fixedT = fitT == "fixed" if fitT is not None else None

    if bounds is None:
        if fixedT:
            bounds = tuple((0, None) for _ in range(4)) + ((p0[4], p0[4]),)
        else:
            bounds = tuple((0, None) for _ in range(len(p0)))  # 下限0, 上限なし

    if fitT is None:
        model_fn = {"dynes": _dynes, "mitrovic": _mitrovic}[model]
        args = (data.V[mask], data.g[mask], model_fn)
        minimized_fn = _residuals_minimize
    else:
        model_fn = {"dynes": _dynesT, "mitrovic": _mitrovicT}[model]
        args = (data.V, data.g, mask, model_fn)
        minimized_fn = _residualsT_minimize

    result = minimize(
        minimized_fn,
        p0,
        bounds=bounds,
        args=args,
        method=method,
        **kwargs,
    )
    if not result.success:
        raise RuntimeError("Fitting failed: " + result.message)

    g_fit, V_fit = _ndarray_for_plot(data.V, mask, model_fn, result.x, interval)

    return FitResult(
        params=FitParameter(*result.x),
        sigmas=FitParameter(
            *_estimate_parameter_errors_minimize(result, data, mask, model_fn)
        ),
        V=V_fit,
        g=g_fit,
        chisq=result.fun,
        model=model,
        fixedT=fixedT,
    )


def _validate_variables_minimize(fitT, method, model):
    """フィッティングの変数を検証する関数"""
    if fitT is not None and fitT not in ["fixed", "variable"]:
        raise ValueError("fitT must be 'fixed' or 'variable'")

    # least_squaresではNone
    if method is not None and method not in ["Nelder-Mead", "L-BFGS-B"]:
        raise ValueError("method must be 'Nelder-Mead' or 'L-BFGS-B'")

    if model not in ["dynes", "mitrovic"]:
        raise ValueError("model must be 'dynes' or 'mitrovic'")


def _ndarray_for_plot(
    V: np.ndarray,
    mask: np.ndarray,
    fn: DynesLikeFn | DynesTLikeFn,
    params: FitParameter,
    interval: float,
) -> tuple[np.ndarray, np.ndarray]:
    """
    フィッティング結果のプロット用のnumpy配列を返す関数
    畳み込み後には端の影響が出るので、広い範囲で計算しておいてから範囲を切り出す
    """
    V_fit = np.linspace(
        V.min(), V.max(), int((V.max() - V.min()) / interval + 1), endpoint=True
    )
    g_fit = fn(V_fit, *params)
    # maskがTrueの範囲は連続しているとは限らないが、面倒なのでここでは連続しているとする
    newmask = (V_fit >= V[mask].min()) & (V_fit <= V[mask].max())
    return g_fit[newmask], V_fit[newmask]


def _estimate_parameter_errors_minimize(
    result: OptimizeResult, data: Data, mask: np.ndarray, fn
) -> np.ndarray:
    """minimize の結果からフィットパラメータの標準偏差を推定する関数"""
    V, g = data.V[mask], data.g[mask]  # フィッティング範囲に絞る

    # 数値ヤコビアン（∂residuals/∂params）
    def wrapped_residuals(params):
        return g - fn(V, *params)

    J = approx_derivative(wrapped_residuals, result.x, method="2-point")
    sigma2 = result.fun / (len(g) - len(result.x))  # 推定された誤差の分散
    cov = sigma2 * np.linalg.pinv(J.T @ J)  # 共分散行列（正規方程式の近似）
    return np.sqrt(np.diag(cov))  # 標準偏差（パラメータ誤差）


def _residuals_ls(
    params: list[float], x: np.ndarray, y: np.ndarray, fn: DynesLikeFn
) -> np.ndarray:
    """フィッティング用の評価関数, least_squares用"""
    return y - fn(x, *params)


def _residualsT_ls(
    params: list[float],
    x: np.ndarray,
    y: np.ndarray,
    mask: np.ndarray,
    fn: DynesTLikeFn,
) -> np.ndarray:
    """
    フィッティング用の評価関数, least_squares用
    畳み込み計算には端の効果が出る。そのため、畳み込み計算自体は全範囲で行うが、
    残差評価はmaskで指定された範囲のみで行う
    """
    residuals = y - fn(x, *params)
    return residuals[mask]


def fit_ls(
    data: Data,
    p0: list[float],
    mask: np.ndarray | None = None,
    bounds: tuple[tuple[float, ...], tuple[float, ...]] | None = None,
    fitT: Literal["fixed", "variable"] | None = None,
    model: str = "dynes",
    interval: float = 0.05,
    **kwargs,
) -> FitResult:
    """
    least_squaresを使用してデータをフィットします。

    Parameters
    ----------
    data : Data
        フィット対象のデータを含むオブジェクト。
    p0 : list of float
        フィットの初期パラメータ。
    mask : np.ndarray or None, optional
        フィットに使用するデータポイントを指定するブール型配列。
        デフォルトは`None`で、すべてのデータポイントを使用します。
    bounds : tuple of tuple of float or None, optional
        パラメータの下限と上限を指定するタプル。
        デフォルトは`None`で、`fitT`の値に応じて自動的に設定されます。
    fitT : {"fixed", "variable"} or None, optional
        温度パラメータを固定するか可変にするかを指定します。
        "fixed"の場合は温度を固定し、"variable"の場合は温度を可変にします。
        デフォルトは`None`で、温度を考慮しません。
    model : {"dynes", "mitrovic"}, optional
        使用するモデルを指定します。デフォルトは`"dynes"`です。
    interval : float, optional
        プロット用のデータ間隔。デフォルトは`0.05`です。
    **kwargs
        `scipy.optimize.least_squares`に渡される追加のキーワード引数。

    Returns
    -------
    FitResult
        フィット結果を含むオブジェクト。

    Raises
    ------
    RuntimeError
        フィットが失敗した場合に発生します。
    """
    _validate_variables_minimize(fitT, None, model)

    if mask is None:
        mask = np.full_like(data.V, True, dtype=bool)

    fixedT = fitT == "fixed" if fitT is not None else None

    if bounds is None:
        if fixedT:
            # 温度を固定する場合、最後のパラメータは温度であるため、範囲を狭くする
            # ここでは1e-5の範囲で固定する
            bounds = ((0,) * 4 + (p0[4] - 1e-5,), (np.inf,) * 4 + (p0[4] + 1e-5,))
        else:
            bounds = ((0,) * len(p0), (np.inf,) * len(p0))  # 下限0, 上限なし

    if fitT is None:
        minimized_fn = _residuals_ls
        model_fn = {"dynes": _dynes, "mitrovic": _mitrovic}[model]
        args = (data.V[mask], data.g[mask], model_fn)
    else:
        minimized_fn = _residualsT_ls
        model_fn = {"dynes": _dynesT, "mitrovic": _mitrovicT}[model]
        args = (data.V, data.g, mask, model_fn)

    result = least_squares(
        minimized_fn,
        p0,
        bounds=bounds,
        args=args,
        **kwargs,
    )
    if not result.success:
        raise RuntimeError("Fitting failed: " + result.message)

    g_fit, V_fit = _ndarray_for_plot(data.V, mask, model_fn, result.x, interval)

    return FitResult(
        params=FitParameter(*result.x),
        sigmas=FitParameter(*_estimate_parameter_errors_ls(result)),
        V=V_fit,
        g=g_fit,
        chisq=np.sum(result.fun**2),
        model=model,
        fixedT=fixedT,
    )


def _estimate_parameter_errors_ls(result: OptimizeResult) -> np.ndarray:
    """least_squares の結果からフィットパラメータの標準偏差を推定する関数"""
    J = result.jac  # ヤコビ行列
    residuals = result.fun  # 残差ベクトル
    n_data = len(residuals)  # データ点の数
    n_params = len(result.x)  # フィットパラメータの数
    dof = n_data - n_params  # 自由度
    s_sq = np.sum(residuals**2) / dof  # 推定された残差分散
    cov = s_sq * np.linalg.pinv(J.T @ J)  # 共分散行列の近似
    return np.sqrt(np.diag(cov))
