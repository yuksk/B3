import dataclasses

from typing import NamedTuple

import numpy as np


class Data(NamedTuple):
    """
    データを格納するための名前付きタプル

    Attributes
    ----------
    T : numpy.ndarray
        温度 (K) を格納する配列。
    V : numpy.ndarray
        電圧 (mV) を格納する配列。
    I : numpy.ndarray
        電流 (mA) を格納する配列。
    g : numpy.ndarray
        コンダクタンス (mS) を格納する配列。
    """

    T: np.ndarray
    V: np.ndarray
    I: np.ndarray
    g: np.ndarray


class FitParameter(NamedTuple):
    """
    フィッティングパラメータを保持するための名前付きタプル。

    Attributes
    ----------
    delta : float
        ギャップの大きさ (mV)
    gamma : float
        Dynesの式のΓ (mV)
    amplitude : float
        全体の大きさを決める係数 (mS)
    offset : float
        オフセット値 (mS)
    temperature : float or None, optional
        温度 (K) デフォルトは None。
    """

    delta: float
    gamma: float
    amplitude: float
    offset: float
    temperature: float | None = None


class FitResult(NamedTuple):
    """
    フィッティング結果を保持するための名前付きタプル。

    Attributes
    ----------
    params : FitParameter
        フィッティングで得られたパラメータ
    sigmas : FitParameter
        フィッティングパラメータの推定誤差
    V : numpy.ndarray
        フィッティング結果をプロットするための電圧値
    g : numpy.ndarray
        フィッティング結果のパラメータを用いて計算したdI/dV値
    chisq : float
        カイ二乗値（フィッティングの適合度を示す指標）
    model : str
        使用したフィッティングモデルの名前
    fixedT : bool | None, optional
        フィッティング中に温度を固定したかどうか（デフォルトはNone）
    Methods
    -------
    annotation_text(temperature)
        グラフの注釈用テキストを生成する
    """

    params: FitParameter
    sigmas: FitParameter
    V: np.ndarray
    g: np.ndarray
    chisq: float
    model: str
    fixedT: bool | None = None

    def annotation_text(self, temperature: float) -> str:
        """
        グラフのアノテーション用のテキストを生成するメソッド。

        Parameters
        ----------
        temperature : float
            観測温度（単位: K）。

        Returns
        -------
        str
            HTML形式のアノテーションテキスト。以下の情報を含む：
            - 観測温度 (<i>T</i><sub>obs</sub>)
            - フィッティング温度 (<i>T</i><sub>fit</sub>)（固定されている場合は "fixed" と表示）
            - ΔおよびΓの値とその誤差（モデルに応じてインデックスが変化）
            - カイ二乗値 (χ<sup>2</sup>)
        """
        delta, gamma = "Δ", "Γ"
        if self.model in ["mitrovic", "mitrovicT"]:
            delta, gamma = "Δ<sub>0</sub>", "Δ<sub>2</sub>"
        text = f"<i>T</i><sub>obs</sub>: {temperature:.2f} K<br>"
        if self.params.temperature is not None:
            text += f"<i>T</i><sub>fit</sub>: {self.params.temperature:.2f} K"
            text += " (fixed)<br>" if self.fixedT else "<br>"
        text += (
            f"{delta}: {self.params.delta:.3f} ± {self.sigmas.delta:.3f} mV<br>"
            f"{gamma}: {self.params.gamma:.3f} ± {self.sigmas.gamma:.3f} mV<br>"
            f"χ<sup>2</sup>: {self.chisq:.2e}"
        )
        return text


@dataclasses.dataclass
class FitResults:
    """
    フィッティング結果のセットを保持するためのデータクラス。

    Attributes
    ----------
    results : list of FitResult
        フィッティング結果を保持するリスト。

    Methods
    ----------
    add(result: FitResult) -> None
        フィッティング結果をリストに追加します。
    delta(sigma: bool = False) -> numpy.ndarray
        全てのフィッティング結果のΔの値を返します。
    gamma(sigma: bool = False) -> numpy.ndarray
        全てのフィッティング結果のΓの値を返します。
    temperature(sigma: bool = False) -> numpy.ndarray
        全てのフィッティング結果の温度の値を返します。
    chisq() -> numpy.ndarray
        全てのフィッティング結果のχ²の値を返します。
    """

    results: list[FitResult] = dataclasses.field(default_factory=list)

    def __iter__(self):
        """
        イテレータを返す。

        Returns
        -------
        iterator
            `results`リストのイテレータ。
        """
        return iter(self.results)

    def add(self, result: FitResult) -> None:
        """
        フィッティング結果を追加するメソッド。

        Parameters
        ----------
        result : FitResult
            追加するフィッティング結果。
        """
        self.results.append(result)

    def delta(self, sigma=False) -> np.ndarray:
        """
        全てのフィッティング結果のΔを返す。

        Parameters
        ----------
        sigma : bool, optional
            Trueの場合、結果そのものを返す。Falseの場合、推定誤差を返す
            デフォルトはFalse。

        Returns
        -------
        numpy.ndarray
            Δの値の配列。
        """
        if sigma:
            return np.array([result.sigmas.delta for result in self.results])
        else:
            return np.array([result.params.delta for result in self.results])

    def gamma(self, sigma=False) -> np.ndarray:
        """
        全てのフィッティング結果のΓを返す。
        Parameters
        ----------
        sigma : bool, optional
            Trueの場合、結果そのものを返す。Falseの場合、推定誤差を返す
            デフォルトはFalse。

        Returns
        -------
        numpy.ndarray
            Γの値の配列。
        """
        if sigma:
            return np.array([result.sigmas.gamma for result in self.results])
        else:
            return np.array([result.params.gamma for result in self.results])

    def temperature(self, sigma=False) -> np.ndarray:
        """
        全てのフィッティング結果の温度を返す。

        Parameters
        ----------
        sigma : bool, optional
            Trueの場合、結果そのものを返す。Falseの場合、推定誤差を返す
            デフォルトはFalse。

        Returns
        -------
        numpy.ndarray
            温度の値の配列。
        """
        if sigma:
            return np.array([result.sigmas.temperature for result in self.results])
        else:
            return np.array([result.params.temperature for result in self.results])

    def chisq(self) -> np.ndarray:
        """
        全てのフィッティング結果のχ²を返す。

        Returns
        -------
        numpy.ndarray
            χ²の値の配列。
        """
        return np.array([result.chisq for result in self.results])
