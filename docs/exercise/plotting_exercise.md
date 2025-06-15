# グラフを描いてみよう 
[課題演習B3](../) > [Python実習](./) > グラフを描いてみよう

<blockquote class="TAonly">
このページの内容の<a href="https://yuksk.github.io/B3/assets/plotting_exercise.ipynb">ノートブック</a>
</blockquote>

ここからは Python を使って**グラフを描画する方法**を学びます。
ここではグラフ描画ライブラリ[plotly](https://plotly.com/python/)を使って実際に可視化してみます。

## 目次
- [基本の折れ線グラフ](#基本の折れ線グラフ)
- [グラフの見た目を調整しよう](#グラフの見た目を調整しよう)
- [関数のグラフを描いてみよう](#関数のグラフを描いてみよう)
- [課題](#課題)

## 基本の折れ線グラフ
「ファイル」から「ドライブの新しいノートブック」を選択して、新しいノートブックを開いてください。
最初のセルには以下のように入力して実行してください。
```python
import plotly.graph_objects as go
```
Python には、基本的な機能だけでなく、追加の便利な機能をまとめた**ライブラリ**が多数あります。
このセルではライブラリを読み込み、利用できるようにしています。
Plotlyはグラフを描画するためのライブラリです。
`as go`は、長い名前を短く書けるように別名をつけています。

次のセルで、簡単なデータを作ってグラフを描いてみましょう。
```python
xdata = [1, 2, 3, 4, 5]
ydata = [1, 4, 9, 16, 25]

fig = go.Figure(
    data=go.Scatter(x=xdata, y=ydata)
)
fig.show()
```
実行すると、次のようなグラフが表示されます。
（画像をクリックすると大きく表示できます。）

<a href="https://yuksk.github.io/B3/assets/plot_first.png"><img src="https://yuksk.github.io/B3/assets/plot_first.png" width=565></a>

Google Colaboratory 上で表示されたグラフは、拡大や縮小、軸の範囲の変更などをインタラクティブに操作できます。
例えば、**グラフ上でドラッグすると表示範囲を拡大でき、ダブルクリックすると元に戻ります。**
また、グラフ右上のメニューから画像として保存することもできます。
ぜひ実際に試してみてください。
<blockquote class="TAonly">matplotlibではなくplotlyを採用した理由がこれ。</blockquote>

## グラフの見た目を調整しよう
グラフを描くだけならば簡単ですが、このままではレポートなどに使うには不十分です。
次のような改善が必要です。
1. 余分な装飾(背景色とグリッド)を省く。グリッドは意図して使うことはありますが、ここでは不要です。
1. グラフ周囲の余白を小さくする。画像をクリックして表示すると不要な余白がよくわかります。
1. 大きさを調整する。適当な大きさにした結果、横長になっています。
1. 横軸と縦軸にラベルをつける。

これらを改善するには、新しいセルに以下を入力して実行します。
```python
fig.update_layout(
    template="simple_white",  # 1番への対策
    margin=dict(t=5, b=5, l=5, r=5),  # 2番への対策, 単位はピクセル
    width=400,  # 3番への対策, 単位はピクセル
    height=400, # 3番への対策, 単位はピクセル
    xaxis=dict(title="x"),  # 4番への対策
    yaxis=dict(title="y"),  # 4番への対策
)
fig.show()
```
次のようなグラフが得られるはずです。

[plot_modified]: https://yuksk.github.io/B3/assets/plot_modified.png
[![修正されたグラフ][plot_modified]][plot_modified]

さらに、以下の変更も加えてみましょう。
1. 目盛りを内向きにして、少し長くする。
1. 上と右にも軸線を描く。
1. フォントサイズを大きくする。
1. 線のみで、マーカーを使わない。

```python
fig.update_layout(
    xaxis=dict(
        mirror=True,  # 2番
        ticks="inside",  # 1番
        ticklen=8,  # 1番
    ),
    yaxis=dict(
        mirror=True,  # 2番
        ticks="inside",  # 1番
        ticklen=8,  # 1番
    ),
    font=dict(size=16)  # 3番
)
fig.update_traces(mode="lines")  # 4番
fig.show()
```

最終的にこのようなグラフになります。

[plot_final]: https://yuksk.github.io/B3/assets/plot_final.png
[![完成したグラフ][plot_final]][plot_final]

<details markdown="1"><summary>説明のために段階を追って修正しましたが、最初からまとめて作ることもできます。</summary>

```python
fig = go.Figure(
    data=go.Scatter(x=xdata, y=ydata, mode="lines"),
    layout=go.Layout(
        template="simple_white",
        margin=dict(t=5, b=5, l=5, r=5),
        width=400,
        height=400,
        xaxis=dict(
            mirror=True,
            ticks="inside",
            ticklen=8,
            title="x",
        ),
        yaxis=dict(
            mirror=True,
            ticks="inside",
            ticklen=8,
            title="y",
        ),
        font=dict(size=16),
    )
)
fig.show()
```
</details>

## 関数のグラフを描いてみよう

例題として、三角関数のグラフを描いてみましょう。
グラフを描くためにはデータを準備する必要があります。

まずは、新しいセルで[NumPy](https://numpy.org/ja/)を読み込みます。
```python
import numpy as np
```
NumPyは、数値計算のための基本的なライブラリです。
特に「多次元配列（ndarray）」を効率よく扱えるのが大きな特徴で、Python標準のリストに比べて大規模なデータ処理が高速に行えます。
また、線形代数や統計などの基本的な数値計算関数も多数備えており、科学技術計算における「土台」となるライブラリです。

次に、プロット用のデータを作成します。
```python
x = np.linspace(0, 6*np.pi, 200) # 0から6*piまで200点の等間隔データ
y1 = np.sin(x)
y2 = np.cos(x)
```

複数の曲線を描く場合は、`go.Figure()`に渡す`data`をリストにします。
```python
fig = go.Figure(
    data=[
        go.Scatter(x=x, y=y1, mode="lines", name="sin"),
        go.Scatter(x=x, y=y2, mode="lines", name="cos"),
    ],
    ...
)
```

他の設定はこれまでと同様にして、次のようなグラフが得られるはずです。

[sincurve_first]: https://yuksk.github.io/B3/assets/sincurve_first.png
[![三角関数のグラフ][sincurve_first]][sincurve_first]

## 課題
AIの助けを活用しながら、グラフ作成・変更を行ってください。

1. 上のsinとcosのグラフを描いてください。
1. そのグラフに次の変更を加えてみましょう。
   - 横軸の目盛りを$\pi$の整数倍の位置に付ける。
   - 凡例を使わず、曲線の横に注釈を加える[^nolegend]。
     [^nolegend]: 凡例を使うと、曲線が色の差異のみによって区別されることになります。
     この状態は、色覚異常の人にとってわかりにくいものになる可能性があるので、できる限り避けるべきです。

     <details markdown="1"><summary>解答例</summary>

     <blockquote class="TAonly">注釈の色を曲線の色に合わせるのは苦戦するかもしれない。色を合わせることは必要ではないが、一方で、AIにどこまでうまく指示を出せるかという訓練になりそう。</blockquote>

     [sincurve_modified]: https://yuksk.github.io/B3/assets/sincurve_modified.png
     [![三角関数のグラフ改善版][sincurve_modified]][sincurve_modified]
     </details>
1. Dynesの式のグラフを描いてみましょう。
   
   $$y = \left|\mathrm{Re}\left[\dfrac{x-i\Gamma}{\sqrt{(x-i\Gamma)^2-\Delta^2}}\right]\right|$$


   1. $x$, $\Delta$, $\Gamma$を引数に取り、$y$を返す関数を作ってください。
   1. $\Delta=1.5$, $\Gamma=0.05$の場合について、$\lvert x\rvert\leq 5$ の範囲でグラフを描いてください。
   1. $\Delta=1.5$に固定して、$\Gamma=0.05$から$\Gamma=0.45$まで0.1きざみで変化させた5本の曲線を1つのグラフに重ねて表示してください。
      曲線ごとの$\Gamma$の値がわかるように注釈を加えてください。

      <blockquote class="TAonly">
        <details markdown="1"><summary>解答例</summary>
        注釈部分で`$\\Gamma=0.05$`のようにきちんと数式表現を使うと、pngで出力した際に注釈がレンダリングされない。
        Kaleidoの仕様らしい。ここでは、`\u0393`として出力している。

        [dynes_gammas]: https://yuksk.github.io/B3/assets/dynes_Gammas.png
        [![Gammaの変化によるDynes関数の変化][dynes_gammas]][dynes_gammas]
        </details>
      </blockquote>
   1. $\Gamma=0.05$に固定して、$\Delta=1.0$から$\Delta=2.0$まで0.2きざみで変化させた5本の曲線を1つのグラフに重ねて表示してください。
      曲線ごとの$\Delta$の値がわかるように注釈を加えてください。

      <blockquote class="TAonly">
        <details markdown="1"><summary>解答例</summary>
        注釈部分で`$\\Delta=1.0$`のようにきちんと数式表現を使うと、pngで出力した際に注釈がレンダリングされない。
        Kaleidoの仕様らしい。ここでは、`\u0394`として出力している。

        [dynes_deltas]: https://yuksk.github.io/B3/assets/dynes_Deltas.png
        [![Deltaの変化によるDynes関数の変化][dynes_deltas]][dynes_deltas]
        </details>
      </blockquote>

---

[上: [Python実習](./)]  
[前: [Pythonの基礎をおさえよう](python_basics)] 
[次: [データ解析演習](data_analysis_exercise)]