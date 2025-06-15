# データ解析
[課題演習B3](../) > データ解析

<blockquote markdown="1" class="TAonly">

以前のデータを使うことを最初から見せること避けるため、受講生向けページではデータIDはまだ見せない。

---

各データはGoogleドライブ上に置かれています。ファイルのIDを`id`とすると、ファイルのURLは以下のとおりです。
```py
url = f"https://drive.google.com/uc?id={id}"
```

## 電気抵抗の温度依存性のデータ
ファイルのIDは以下のとおりです。
```py
id = "1gR1Unektl7YaMqWw7lWTTd4GHTrt7UmB"
```
ラベルなしで1行目からデータが並んでいます。
3列のフィールドがあります。
1列目が抵抗値 (Ω)、2列目が温度 (K) です。
3列目は無視して構いません。
各列はカンマではなくタブで区切られています。

## SIN接合のデータ
ファイルのIDをPythonの辞書としてまとめたものは以下のとおりです。
```py
ids = {
    "7.6K": "1-1kC-tU1fTu6tiXykPu8S2CxRUx4DL0V",
    "7.5K": "1vCWcANj1yTjPRCvuK61SqPmy3RGcay0A",
    "7.4K": "1R9oTfltMTc5xxpaIYL1IXqtgNkTtPmPF",
    "7.3K": "1Lqa1MiP--Rev9Bqvf6EEnxLhIx8IcYF7",
    "7.2K": "1GgvlPcH3rD_IMqDCv-EUYfEI0iPi8q0x",
    "7.1K": "1e61gyW4Qi5TrFTfDSNThpx7DH9ROSUlo",
    "7.0K": "1c9MVYWfQfD4V0NjrTAShE-FJnZVcRmS0",
    "6.9K": "1bow1ohABVS6o9lBA-poaIi1IDdXFuYrP",
    "6.8K": "19yd4RoKMv-0tgRFDNT3mUmuXrSWDbXjO",
    "6.7K": "1c77dSFOT6L17jaPssawnhyJtkSF7oiO6",
    "6.6K": "1aX-rurjGOkTEu9QuaQlKDhvXevGOEBH3",
    "6.5K": "1zEKxpZlN_CiIQkqL7xZ59UjyJhMkSdl9",
    "6.4K": "1djKGbb3IFMjbCQWHfdUREFoUyNrfsGQA",
    "6.3K": "1DZ-gcPdBHU-UArZUYXL5hslCfx4pCHFL",
    "6.2K": "1_-591A1yk2KaJuAZqDSIsczhjIlFJq2E",
    "6.1K": "1tCPt_qUKBdWOCt8JV-nxCcTS-dSozXcF",
    "6.0K": "1ODm0D9bFEXwuRtr6sD9KIjiVvxZzyP6h",
    "5.9K": "1YBG8W6CTZXCanr8ClAn2G_0-8zECZLS3",
    "5.8K": "1JaR4ggpW5j_rj_1M-E2IDybHpFxCJaoO",
    "5.7K": "17JfA2Rxr00brBbWJzkvJvrwNMTTpj-tb",
    "5.6K": "1Q7klGu_tkxwCbkeAuL1JnfJSEHPZOVH8",
    "5.5K": "1mLy_h08IsNV0CITPA_MDKvnkZ9MK44gF",
    "5.4K": "1BJXabjV01eX2-TrTPKEla9DuFIqdYICE",
    "5.3K": "1ofMEpkXyXBFXh6JXAwpx2F5rTdscvVce",
    "5.2K": "1NyLc40hAlYilcN-bPTHxkOzuyTpufHwF",
    "5.1K": "16VIW0718ycZMq-EnoO54-fvUPohK4hvX",
    "5.0K": "1XSZL1GuKr3bJGLCWny9czFul-aCoG2rg",
    "4.9K": "1BDCpU7D_MPSD7jleo4NjFFJOFYwHyHHs",
    "4.8K": "19xiTk6kAfQ0vnYK1wINuvusz8BdeXxBD",
    "4.7K": "1-Fg9WuABE0cEBv8MC2O4KJ3GIv3ZSp5C",
    "4.6K": "1oVuP2nEcmc5i6clFy6_y7Pb9PhahB-Cp",
    "4.5K": "1imP-gCviqyEPfQDBR14fhtSNZ6W3_3pk",
    "4.4K": "15AQi_6Z2SMIH4IMRvSpBd64EFoViSWtr",
    "4.3K": "1YZlz55uT-_01sfiYlBHrsrs6RLBOCfIv",
    "3.8K": "1FE1m4fyuhJ9kRvuXsmt2mi0EprZ_YYF-",
    "3.3K": "1mYfNNKfKThdjnpRjoqdiMg3o-NQqWimn",
    "2.8K": "1AU8TJ_FY9ximNaf3sh7Qej9kyh5i13zM",
    "2.3K": "13EwggfqmplmY_vkHu_uSlM5AlJirj_aN",
    "1.8K": "1ZSHRlQGRJ17XkycRo45tnXmJfz5iv1bd",
    "1.7K": "1-iuc_Ac5xrKKW0csFl5IxPq1Btb7vn2c",
    "1.6K": "1yJQ37wLNQCpXycD7DL5GFpHkFDIUr2K5",
}
```
各データファイルは、1行目がラベルで、3列のフィールドからなります。
1列目が測定時の温度 (K)、2列目が接合の電圧 (μV)、4列目が電流 (μA) です。
各列はタブで区切られています。
</blockquote>

## 解析
解析の手順のおおよそは以下のとおりです。
<blockquote class="TAonly">
2025年前期には、以下のTA向け部分はすべて受講生に見せていた。
これだけの情報があれば、読み進めることで特にこちらから助けることなくできる。
</blockquote>

### データの読み込みと確認
1. すべてのデータを読み込みます。
   <blockquote class="TAonly">
      <ul class="my">
         <li class="bulb">各温度のデータを別々の変数に読み込むよりも、1つのリストにまとめておく方が後で取り扱いが容易です。</li>
         <li class="bulb">電圧の単位を mV に変えておくとよいです。値は 1 に近い方が扱いやすいです。</li>
      </ul>
   </blockquote>

1. <i>I</i>-<i>V</i>カーブをプロットします。
   <blockquote class="TAonly">
      <ul class="my">
         <li class="question">電圧が非等間隔であることを確認しましょう。</li>
         <li class="question">超伝導を示す特徴が意図通りにプロットされていますか？</li>
      </ul>
   </blockquote>

1. d<i>I</i>/d<i>V</i>を計算して、d<i>I</i>/d<i>V</i>カーブをプロットします。
   <blockquote class="TAonly">
      <ul class="my">
         <li class="question">d<i>I</i>/d<i>V</i>カーブから見積もると、$T_c$はおおよそどのくらいですか？</li>
         <li class="warning">微分を計算する際には、データが非等間隔であることに注意が必要です。</li>
         <li class="bulb">d<i>I</i>/d<i>V</i>の次元は A/V = S (ジーメンス) です。</li>
      </ul>
   </blockquote>

### Dynesの式を用いたフィッティング
1. 最低温のd<i>I</i>/d<i>V</i>データをDynesの式でフィッティングします。
   <blockquote class="TAonly">
      <ul class="my">
         <li class="question">測定データとフィッティング結果を重ねてプロットして、比較してみましょう。
         どのような特徴がありますか？</li>
         <li class="bulb">️フィッティングのライブラリとしては、 <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html"><code>scipy.optimize.least_squares</code></a> または <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.minimize.html"><code>scipy.optimize.minimize</code></a> のどちらかを使うと良いです。
         後で有限温度の効果を取り入れるところまで一貫した取り扱いが可能となります。</li>
         <li class="warning"><a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.curve_fit.html"><code>scipy.optimize.curve_fit</code></a> は有限温度の効果を取り入れるときに困難が生じます。
         (このライブラリは使いやすいですし、この部分だけであれば最適な選択ですが、後で結局使えなくなります。)</li>
         <li class="warning">一般に、非線形最小二乗法ではフィッティングの初期値に注意が必要です。
         真の値から離れていると、計算が局所最適解に収束してしまい、大域最適解を得ることができない場合があります。
         </li>
      </ul>
   </blockquote>

1. 他の温度のd<i>I</i>/d<i>V</i>データも同様にフィッティングして、プロットします。
   <blockquote class="TAonly">
      <ul class="my">
         <li class="question">フィット結果とデータは合致しますか？
         特に、3 K から 5 Kくらいではどうですか？</li>
      </ul>
   </blockquote>

### 有限温度の効果を加えたフィッティング
1. Dynesの式に有限温度の効果を加えた式をプロットします。  
   <ul class="my">
      <li class="bulb">畳み込み計算には、以下のようにして読み込むことができる<code>convolve()</code>を使ってください。
      <pre><code>!wget -O convolve_module.py https://yuksk.github.io/B3/assets/convolve.py
      from convolve_module import convolve</code></pre>
      <code>convolve</code>はSimpson公式を使った積分計算を実行することで、非等間隔データに対しても畳み込み計算を行えるようにしています。
      <details><summary><code>convolve</code>の説明</summary>

      <pre><code>convolve(fn1, args1, fn2, args2, x)</code></pre>
      <p><b>パラメータ</b></p>
      <dl>
         <dt><code>fn1</code>: 呼び出し可能オブジェクト</dt>
         <dd>畳み込みに使用する最初の関数。
         <code>fn1(x, *args1)</code>のように第一引数が独立変数で、残りがパラメータという形であること。</dd>
         <dt><code>args1</code>: リスト、タプルなど配列状オブジェクト</dt>
         <dd><code>fn1</code> に渡される追加の引数。</dd>
         <dt><code>fn2</code>: 呼び出し可能オブジェクト</dt>
         <dd>畳み込みに使用する2番目の関数。
         <code>fn2(x, *args2)</code>のように第一引数が独立変数で、残りがパラメータという形であること。</dd>
         <dt><code>args2</code>: リスト、タプルなど配列状オブジェクト</dt>
         <dd><code>fn2</code> に渡される追加の引数。</dd>
         <dt><code>x</code>: numpy配列</dt>  
         <dd>畳み込みを計算する独立変数のデータ点。</dd>
      </dl>
      <p><b>戻り値</b></p>
      <dl>
         <dt>numpy配列</dt>
         <dd>畳み込み積分の結果を含むnumpy配列。</dd>
      </dl>
      <p><b>例</b></p>
      <pre><code>&gt;&gt;&gt; def fn1(x, a):
      ...     return a * x
      &gt;&gt;&gt; def fn2(x, b):
      ...     return np.exp(-b * x**2)
      &gt;&gt;&gt; x = np.linspace(0, 1, 100)
      &gt;&gt;&gt; result = convolve(fn1, (2,), fn2, (0.5,), x)
      &gt;&gt;&gt; print(result)</code></pre>
      </details>
      </li>
   </ul>
   <blockquote class="TAonly">
      <ul class="my">
         <li class="bulb">有限温度の効果を加えるには以下のような畳み込み計算をします。<br />
         $\displaystyle\rho_\mathrm{D}^\prime(x)=\int \rho_\mathrm{D}(x^\prime)b(x-x^\prime, T)\mathrm{d}x^\prime$<br />
         $\rho_D$はDynesの式です。$b$ がどのような関数であるかは教科書を復習してください。</li>
         <li class="question">$\rho_\mathrm{D}^\prime(V)$ が最低温での測定データをおおよそ再現するような $\Gamma$ と $\Delta$ の値を探してみましょう。
         温度は測定温度を用います。
         畳み込み計算の結果として計算範囲の端で値が減少しますが、一旦、ここでは無視して構いません。</li>
         <li class="question">同じ $\Gamma$ と $\Delta$ の値で $\rho_\mathrm{D}(V)$ をプロットし、有限温度の効果を確かめましょう。</li>
         <li class="warning">プロットするために $\rho_\mathrm{D}^\prime(x)$ を計算するだけならば、<a href="https://numpy.org/doc/2.1/reference/generated/numpy.convolve.html"><code>numpy.convolve</code></a> や <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.convolve.html"><code>scipy.signal.convolve</code></a> を使うことができます。
         しかし、$\rho_\mathrm{D}^\prime$ を用いてフィッティングを行うことを考えると、これらのライブラリを使うことはできません。
         データの電圧が非等間隔であるためです。
         <details><summary>理由のもう少し詳細な説明</summary>

         $\rho_\mathrm{D}^\prime(x)$を用いてデータを最小二乗法でフィッティングするということは、以下のような残差平方和 <i>E</i> を最小化するということです。
         （$g_n$ と $V_n$ はある温度における<i>n</i>番目の d<i>I</i>/d<i>V</i> と <i>V</i> の値です。）  
         $\displaystyle E = \sum_{n=0}^{N-1} \left[g_n-\rho_D^\prime(V_n)\right]^2 = \sum_{n=0}^{N-1} \left[g_n-\int \rho_\mathrm{D}(x^\prime)b(V_n-x^\prime, T)\mathrm{d}x^\prime\right]^2 \sim \sum_{n=0}^{N-1} \left[g_n-\sum_m\rho_\mathrm{D}(V_m)b(V_n-V_m, T)\delta V_m\right]^2$<br />
         <code>convolve</code>では、積分計算をSimpson公式を使って実行しています。
         一方で、$V_n$が等間隔ではないとき、この畳み込み計算に <a href="https://numpy.org/doc/2.1/reference/generated/numpy.convolve.html"><code>numpy.convolve</code></a> や <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.convolve.html"><code>scipy.signal.convolve</code></a> を使うことはできません。
         これらのライブラリでは、2つの配列 $f_n$ と $g_n$ に対して $\displaystyle\sum_{n=0}^{N-1}f_ng_{m-n}$ を計算するためです。
         </details>
         </li>
      </ul>
   </blockquote>

1. 最低温のd<i>I</i>/d<i>V</i>データを有限温度の効果を入れたDynesの式でフィッティングします。
   温度は測定温度を用います。
   <blockquote class="TAonly">
      <ul class="my">
         <li class="question">測定データとフィッティング結果を重ねてプロットして、比較してみましょう。
         Dynesの式のみの場合と比べてフィッティング結果はどうなりますか？</li>
         <li class="warning">$\rho_\mathrm{D}^\prime(V)$ に現れる端の効果がフィッティングに影響しないように、$\rho_\mathrm{D}^\prime(V)$ をそのまま全部使うのではなく、端を除いた部分のみをフィッティングに使う工夫が必要になります。
         (<a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.curve_fit.html"><code>scipy.optimize.curve_fit</code></a> がここでは使えない理由です。)</li>
         <li class="bulb">フィッティングのライブラリとしては、先に述べたように、<a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html"><code>scipy.optimize.least_squares</code></a> または <a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.minimize.html"><code>scipy.optimize.minimize</code></a> のどちらかを使います。
         <ul>
            <li class="bulb"><a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html"><code>scipy.optimize.least_squares</code></a> を使う際には、第一引数として渡す関数を、端の部分を取り除いた残差ベクトルを返すように定義すればよいです。</li>
            <li class="bulb"><a href="https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.minimize.html"><code>scipy.optimize.minimize</code></a> を使う際には、第一引数として渡される評価関数を、端の部分を取り除いた残差平方和を返すように定義すればよいです。</li>
         </ul></li>
      </ul>
   </blockquote>
   
1. 他の温度のd<i>I</i>/d<i>V</i>データも同様にフィッティングして、プロットします。
   <blockquote class="TAonly">
      <ul class="my">
         <li class="question">Dynesの式のみの場合と比べて結果はどうですか？</li>
      </ul>
   </blockquote>


### BCS理論の予測との比較
1. $2\Delta(0)/k_\mathrm{B}T_c$
   <ul class="my">
      <li class="question">$\Delta(0)$の値は？最低温でのフィッティングで得られた $\Delta$ を $\Delta(0)$ とします。</li>
      <li class="question">$2\Delta(0)/k_\mathrm{B}T_c$ の値は?</li>
      <li class="question">$2\Delta(0)/k_\mathrm{B}T_c$ が 3.53 から離れている場合、その理由は？
      <blockquote class="TAonly">
         <ul>
            <li class="question">Pbのデバイ温度は？</li>
            <li class="question">$N(0)V$の値を計算するとどうなりますか？</li>
         </ul>
      </blockquote>
      </li>
   </ul>

1. $\Delta(T)$
   <ul class="my">
      <li class="question">ギャップの大きさの温度依存性はどうなりますか？プロットしてみましょう。</li>
      <li class="question"> 理論式（近似式）と比較するとどうですか？
      ギャップ関数の温度依存性は、以下の式でよく近似されることが知られています。<br />
      $\Delta(T)\sim\Delta(0)\tanh\left(1.74\sqrt{\dfrac{T_c}{T}-1}\right)$
      </li>
   </ul>

---

[上: [課題演習B3](../)]  