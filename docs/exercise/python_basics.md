# Pythonの基礎をおさえよう
[課題演習B3](../) > [Python実習](./) > Pythonの基礎をおさえよう

ここでは、課題演習B3に必要となる**最小限の基礎事項**を取り扱います。
あくまで課題演習B3の解析を進めるための準備であり、プログラミング言語として体系的に学ぶものではありません。
必要な部分だけを取り出すため、全体を学ぶというよりは**つまみ食いのように進んでいく**ことになります。
より広く学びたい場合や不明な点が出た場合には、以下の参考資料を参照してください。

- [Python公式ドキュメント](https://docs.python.org/ja/3/)  
  何かわからないことがあったら、まず公式ドキュメントを参照するのが最も確実です。
  学習が進むほど、その有用性が実感できるはずです。
  [チュートリアル](https://docs.python.org/ja/3/tutorial/index.html)も充実しています。
- [ゼロから学ぶPython](https://kaityo256.github.io/python_zero/)  
  初学者向けにまとめられた慶應義塾大学での講義資料です。

## 目次
- [データ型](#データ型)
- [条件分岐と繰り返し](#条件分岐と繰り返し)
- [関数](#関数)
- [課題](#課題)

## データ型
「[Google Colabotoryを使ってみよう](colab_basics)」では、特に断りなく「変数」という言葉を使いました。
実際には、**変数とはメモリ上のビット列(0と1の列)の位置を指し示すもの**と考えることができます。
このビット列は、整数だけでなく、小数点を含む数や文字列など、さまざまな情報を表現することができます。

このとき、**ビット列をどのように解釈するか**を指定する必要があり、その解釈を「データ型」と呼びます。

Pythonでは、データ型を明示的に指定する必要はなく、**代入した値によって自動的に型が決まる**のが特徴です。
ここでは解析によく使うものを紹介します。

### 整数と浮動小数点数
整数を代入すると、変数は[`int`型](https://docs.python.org/ja/3/library/functions.html#int)になります。
変数の型は`type()`で知ることができます。
```python
int1 = 4
type(int1) # -> int
```
`#`以降はコメントとして、実行されません。（無視されます。）
ここでは、このセルを実行すると、`int`と出力されることを意味します。

小数点を含む数字は[`float`型](https://docs.python.org/ja/3/library/functions.html#float)になります。
```python
float1 = 2.0
type(float1) # -> float
```

### 複素数 ([`complex`型](https://docs.python.org/ja/3/library/functions.html#complex))
虚数単位は`i`ではなく`j`を使います。
```python
complex1 = 2 + 1j
print(complex1.real) # -> 2.0
print(complex1.imag) # -> 1.0
```
実部、虚部は整数で入力しても浮動小数点数として扱われます。

### 真偽値 ([`bool`型](https://docs.python.org/ja/3/library/functions.html#bool))
真(`True`)または偽(`False`)の2値をとり、条件分岐などでよく使います。
```python
print(1 == 1) # -> True
print(1 != 1) # -> False
```

浮動小数点数の等号比較には注意が必要です。
```python
print(0.1 * 3 == 0.3) # -> False
print(0.1 * 3) # -> 0.30000000000000004 
```
浮動小数点数は、内部的にはその数値に最も近い近似値を扱っています。
そのため、誤差を持つことが原因です。

### 文字列 ([`str`型](https://docs.python.org/ja/3/library/stdtypes.html#str))
`" "`または`' '`で囲むと文字列になります。
`+`で連結することができます。
```python
str1 = "弁慶がな"
str2 = "ぎなたを持って"
str1 + str2 # -> "弁慶がなぎなたを持って"
```

数値を含める場合には[f文字列](https://docs.python.org/ja/3/tutorial/inputoutput.html#formatted-string-literals)が便利です。
```python
print(f"りんごが{int1}個あります") # -> りんごが4個あります
print(f"image{int1:03d}.jpg") # -> image004.jpg 
```

### リスト ([`list`型](https://docs.python.org/ja/3/library/stdtypes.html#list))
複数の値を順番付きで保持します。
```python
list1 = [int1, float1, str1+str2]
list1[1] # -> 2.0
```

要素の変更や追加が可能です。
```python
list1[1] = complex1
list1.append(-1)
list1 # -> [4, 2+1j, '弁慶がなぎなたを持って', -1]
```

### タプル ([`tuple`型](https://docs.python.org/ja/3/library/stdtypes.html#tuple))
リストに似ていますが、**不変（変更不可）** です。
```python
tuple1 = (1, 3, 5)
tuple1[0] # -> 1 
```

タプルを使うと、一度に複数の変数に代入できます。
```python
a, b = 2, 3
```

### 辞書 ([`dict`型](https://docs.python.org/ja/3/library/stdtypes.html#dict))
**キーと値**を保持します。
```python
dict1 = {"spinach": 1, "tomato": 2, "eggplant": 4}
dict1["eggplant"] # -> 4
```

## 条件分岐と繰り返し
### 条件分岐
真偽によって処理を分けるときには[**`if`文**](https://docs.python.org/ja/3/tutorial/controlflow.html#if-statements)を使います。
```python
if 1 > 2:
    print("実行されない")
else:
    print("表示される")
# -> 表示される
```

複数の条件を順番に判定したいときは、`elif`を使います。
```python
score = 75
if score >= 96:
    print("合格（優秀）")
elif score >= 60:
    print("合格")
else:
    print("不合格")
# -> 合格
```

論理演算子`and`, `or`, `not`を使うと、複雑な条件を扱うこともできます。
```python
temperature_celsius = 28  # 気温（℃）
is_raining = True         # 雨が降っているか
is_windy = False          # 風が強いか

# and の例
if (temperature_celsius >= 25) and is_raining:
    print("蒸し暑い日です")

# or の例
if is_raining or is_windy:
    print("洗濯物を干すには不適です")

# not の例
if not is_windy:
    print("風は弱いです")

# -> 蒸し暑い日です
# -> 洗濯物を干すには不適です
# -> 風は弱いです
```

### 繰り返し
繰り返し処理には[**`for`文**](https://docs.python.org/ja/3/tutorial/controlflow.html#for-statements)を使います。
```python
for i in range(3):
    print(i)
# -> 0
# -> 1
# -> 2
```

リストなどを繰り返しに使うこともできます。
```python
for x in list1:
    print(x)
# -> 4
# -> 2+1j
# -> 弁慶がなぎなたを持って
# -> -1
```

繰り返しの番号が欲しいときには、[`enumerate()`](https://docs.python.org/ja/3.13/library/functions.html#enumerate)を使います。
```python
for index, value in enumerate(list1):
    print(f"{index}番目は {value} です")
# -> 0番目は 4 です
# -> 1番目は 2+1j です
# -> 2番目は 弁慶がなぎなたを持って です
# -> 3番目は -1 です
```

辞書も繰り返し処理に使えます。
`items`は`(キー, 値)`のタプルを順に取り出します。
```python
for key, value in dict1.items():
    print(f"{key} は {value} 個あります")
# -> spinach は 1 個あります
# -> tomato は 2 個あります
# -> eggplant は 4 個あります
```

## 関数
### 関数とは
関数は、よく使う処理をまとめて名前をつけたものです。
同じ処理を繰り返し書かなくても、関数を呼び出すだけで実行できます。
```python
def greet():
    print("こんにちは")

greet()
# -> こんにちは
```

### 引数（パラメータ）
関数に値を渡すことができます。
```python
def square(x):
    return x * x

square(3)
# -> 9
```
上の例では`return`を使って、計算結果を呼び出し元に返しています。
これを「戻り値」と呼びます。

### 複数の引数・デフォルト値
引数は複数指定できます。また、デフォルト値を設定することもできます。
```python
def power(base, exp=2):
    return base ** exp

power(2) # -> 4
power(2, 3) # -> 8
```

### スコープ（変数の有効範囲）
関数の中で定義した変数は、外からは使えません。これをローカル変数といいます。
```python
def func():
    x = 10
    return x

func() # -> 10
# print(x)  # エラー：外からは使えない
```

## 課題
次の漸化式で定義される数列を考えます。

$$x_{n+1} = a x_n (1 - x_n), \qquad n \geq 1,\qquad x_1 = 0.1$$

1. $a$を引数として、$x_{991}$から$x_{1000}$までリストとして返す関数を定義してください。
2. $a=3.9$のときの関数の戻り値を表示してください。

AIを使えば一瞬で答えが出ますが、ここはぜひ自分で考えてみてください。
ここまで学んだ内容のみで答えにたどり着けるはずです。

---

[上: [Python実習](./)]  
[前: [Google Colabotoryを使ってみよう](colab_basics)] 
[次: [グラフを描いてみよう](plotting_exercise)]