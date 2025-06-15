# データ解析演習
[課題演習B3](../) > [Python実習](./) > データ解析演習

<blockquote class="TAonly">
このページの内容の<a href="https://yuksk.github.io/B3/assets/data_analysis_exercise.ipynb">ノートブック</a>
</blockquote>

これまでに学んだことを活かして、より実戦的な例をみていこう。

## 目次
- [データを読み込む](#データを読み込む)
- [データをプロットする](#データをプロットする)
- [フィッティングする](#フィッティングする)

## データを読み込む
ここでは、固体Arの低温比熱データ[^Finegold]を使います。
データはcsv形式で保存されており、[pandas](https://pandas.pydata.org/)を使って [**データフレーム**](https://pandas.pydata.org/docs/getting_started/intro_tutorials/01_table_oriented.html#min-tut-01-tableoriented)に読み込みます。
データフレームは「行と列からなる表(Excelのようなもの)」と考えてください。

[^Finegold]: [L. Finegold and N. E. Phillips, Phys. Rev. 177, 1383 (1969)](https://doi.org/10.1103/PhysRev.177.1383)

新しいノートブックを開き、最初のセルに以下を入力して実行してください。
```python
import pandas as pd

url = "https://yuksk.github.io/B3/assets/specific_heat_Ar.csv"
df = pd.read_csv(url)
print(df.head())  # 最初の5行を表示する
```

出力例:
```
     温度(K)  比熱(mJ/mol/K)
0   0.3960        0.1553
1   0.4367        0.2130
2   0.4840        0.2818
3   0.4969        0.3041
4   0.5332        0.3765
```
ここで表示されているのがデータフレームです。
左側の 0,1,2,… はインデックス、上の行は列ラベル、各セルに数値が入っています。

### 課題1
1. 温度の列を取り出して表示してください。
1. 温度の3乗の列を新しく作って`df`に追加してください。

## データをプロットする
読み込んだデータをプロットしましょう。
正しく読み込まれていることを確認するためにも、データの特徴を把握するためにも、プロットは欠かせません。

### 課題2
1. 横軸を温度、縦軸を比熱とする散布図を作ってください。
   <blockquote class="TAonly">実戦的なグラフを作る。Plotlyデフォルトのままではなく、必要な修正ができるように。</blockquote>

   - 図の大きさや余白、フォントサイズなどはそれらしい値にしてください。(デフォルトのままにしないように。)
   - 横軸ラベル: "<i>T</i> (K)", 縦軸ラベル: "<i>C</i> (mJ/mol/K)"  
     (変数は斜体にするのが慣例です。)

     <details markdown="1"><summary>解答例</summary>

     [specific_heat_Ar]: https://yuksk.github.io/B3/assets/specific_heat_Ar.png
     [![Arの比熱][specific_heat_Ar]][specific_heat_Ar]
     </details>

1. 横軸を温度の3乗、縦軸を比熱とするグラフを作ってください。
   <blockquote class="TAonly">データが直線上に並ぶことを見て、比熱が温度の3乗に比例することを確認する</blockquote>

   - 広い値域を確認するため、両対数グラフにしてください。

     <details markdown="1"><summary>解答例</summary>

     [specific_heat_Ar_T3]: https://yuksk.github.io/B3/assets/specific_heat_Ar_T3.png
     [![Arの比熱][specific_heat_Ar_T3]][specific_heat_Ar_T3]
     </details>

## フィッティングする
フィッティングとは、データにもっともよく合うモデル(式)を探すことです。

Pythonでは数値計算ライブラリ[SciPy](https://scipy.org/)を使います。
SciPyはNumPyを基盤としたライブラリで、物理や工学で必要となる数値計算の道具を幅広く提供しています。
例えば、積分・微分方程式・最適化・統計などを扱う関数が揃っています。
ここでは、その中の「最適化モジュール」[`scipy.optimize`](https://docs.scipy.org/doc/scipy/reference/optimize.html)から[`curve_fit`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.curve_fit.html)を使います。
`curve_fit`は、与えられたモデル式がデータに最もよく合うようにパラメータを調整する処理を自動で行ってくれる関数です。

<details markdown="1"><summary>フィッティングのもう少し詳しい説明</summary>

例として、自由落下する物体を時刻 $t_0,\ t_1,\ t_2,\ \dots$で測定したデータがあるとします。
空気抵抗を無視すれば、高さ$h$は

$$h = c_0 + c_1t + c_2t^2$$

で表されます。

観測データにもっとも合う係数$c_0,\ c_1,\ c_2$は、残差$E$

$$E = \sum_n\left[h_n - (c_0+c_1t_n+c_2t_n^2)\right]^2$$

が最小になるように決めます(最小二乗法)。

Scipyの`curve_fit`は、この最小二乗法を自動的に実行してくれる関数です。
</details>

課題2で見た通り、比熱は温度の3乗に比例しています。
そこで、$C= aT^3$でArの比熱をフィッティングしてみましょう。

```python
from scipy.optimize import curve_fit

def model(T, a):
    return a * T ** 3

popt, pcov = curve_fit(model, df["温度(K)"], df["比熱(mJ/mol/K)"])
```
### 課題3
1. `curve_fit()`の返り値`popt`と`pcov`の意味を調べてください。
   AIに聞けば簡単に答えが返ってきます。しかし、その答えが正しいのか[公式ドキュメント](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.curve_fit.html)を参照して確認してください。
1. 実際にフィッティングを行い、パラメータ$a$とその誤差を求めてください。
   <blockquote class="TAonly">$a = 2.582 \pm 0.004$</blockquote>
1. 格子振動の低温比熱は次の式で表されます。

   $$C = \dfrac{12}{5}\pi^4R\left(\dfrac{T}{\Theta_D}\right)^3$$

   ここで$R$は気体定数、$\Theta_D$はデバイ温度です。
   上のフィッティング結果からArのデバイ温度を求めてください。
   円周率と気体定数は[`scipy.constants`](https://docs.scipy.org/doc/scipy/reference/constants.html#module-scipy.constants)に定義されています。
   <blockquote class="TAonly">$\Theta_D = 90.964 \pm 0.043$ K<br>
   $\Theta_D$の誤差は$a$の誤差から誤差伝播を使って評価するか、フィッティング関数から$\Theta_D$を直接求めるようにしておいて<code>pcov</code>を評価するか、どちらかが必要であることに注意。</blockquote>
1. フィッティング結果の曲線($aT^3$)と実験データを重ねて表示してください。
   - 実験データはマーカーで表示
   - フィッティング結果は線で表示
   - 横軸は温度の3乗

     <details markdown="1"><summary>解答例</summary>

     <blockquote class="TAonly">
     実験データとフィッティング結果をあえて同じ色で表示している。この課題だけであればフィッティング結果はデフォルトのオレンジのままでも良い。しかし、課題4では色をそろえることになる。</blockquote>

     [specific_heat_Ar_fit]: https://yuksk.github.io/B3/assets/specific_heat_Ar_fit.png
     [![Arの比熱フィット][specific_heat_Ar_fit]][specific_heat_Ar_fit]
     </details>

### 課題4
固体Krの低温比熱データ[^Finegold]についてもArと同じフィッティングをしてみましょう。
結果を比較すると物質による違いが見えてきます。

1. Krの比熱データを読み込み、Arと同様に解析してデバイ温度とその誤差を求めてください。  
   データファイルのURLは https://yuksk.github.io/B3/assets/specific_heat_Kr.csv です。
   <blockquote class="TAonly">$\Theta_D = 70.692 \pm 0.057$ K</blockquote>
1. 結果を課題3のArの結果のグラフに重ねて表示してください。

   <details markdown="1"><summary>解答例</summary>

   <blockquote class="TAonly">実験データとフィッティング結果の色をそろえている。デフォルトのままでは4色使うことになりわかりづらい。グラフの色を意図した通りに変えられるようにしてもらうのが意図。ここではデフォルト色で合わせたが他の色でも良い。これができれば注釈の色を合わせることも難しくないはず。</blockquote>

   [specific_heat_Kr]: https://yuksk.github.io/B3/assets/specific_heat_Kr.png
   [![Krの比熱フィット][specific_heat_Kr]][specific_heat_Kr]
   </details>

### 課題5
Pbの比熱のデータ[^Stedman]からデバイ温度を求めてみましょう。

[^Stedman]: [R. Stedman et al., Phys. Rev. 162, 549 (1967)](https://doi.org/10.1103/PhysRev.162.549)

このデータは広い温度域で取られているので、低温での近似式(課題3)ではなく以下の式を使います。

$$\displaystyle C = 9R\left(\dfrac{T}{\Theta_D}\right)^3\int_0^{\Theta_D/T}\dfrac{x^4e^x}{(e^x-1)^2}\mathrm{d}x$$  

1. データを読み込み、プロットして確認したのち、上記の式でフィッティングしてデバイ温度とその誤差を求めてください。
   積分計算には[`scipy.integrate.quad`](https://docs.scipy.org/doc/scipy/tutorial/integrate.html#general-integration-quad)を使います。  
   データファイルのURLは https://yuksk.github.io/B3/assets/specific_heat_Pb.csv です。
   <blockquote class="TAonly">$\Theta_D = 90.122 \pm 0.713$ K</blockquote>
1. 実験データとフィッティング結果を重ねて表示するグラフを作ってください。
   横軸を対数目盛とする方対数グラフが結果の表示に適しています。
   <blockquote class="TAonly">パラメータが1個しかないな関数でデータが良くフィッティングできる驚きを体験して欲しいので、解答例はあえて載せていない。</blockquote>

---

[上: [Python実習](./)]  
[前: [グラフを描いてみよう](plotting_exercise)] 