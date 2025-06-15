import numpy as np
from typing import Callable
from scipy.integrate import simpson


def convolve(
    fn1: Callable,
    args1: tuple[float, ...],
    fn2: Callable,
    args2: tuple[float, ...],
    x: np.ndarray,
) -> np.ndarray:
    """
    非等間隔データの畳み込みを計算する関数。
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
