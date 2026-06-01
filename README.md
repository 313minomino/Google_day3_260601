# 第３回　モジュールとデバック（電卓の課題）

## コードの目的
- 計算したリストのリストを四則演算できるようにする。
- プログラムの動作を確認するテストケースを網羅する
- 括弧、絶対値、小数の切り捨て、四捨五入にも対応する

## アルゴリズム
### typeを判別する
`def tokenize(line:list) -> list:`  
リストの要素全てのtypeを判別することで、tokenを発行するための適切な処理の準備をする。
### 数字にtokenを発行する
`def read_number(line:list, index:int) -> tuple[dict, int]:`

演算する数字のかたまりになるようにまとめ、NUMBERのtypeとまとめてtokenを発行する。
このプログラムでは自然数と小数を処理できるようにした。
### 四則演算の記号にtokenを発行する
- `def read_plus(line:list, index:int) -> tuple[dict, int]:`
- `def read_minus(line:list, index:int) -> tuple[dict, int]:`
- `def read_times(line:list, index:int) -> tuple[dict, int]:`
- `def read_div(line:list, index:int) -> tuple[dict, int]:`

+、-、*、/にそれぞれのtypeを示したtokenを発行する。
### 括弧、絶対値、小数の切り捨て、四捨五入にtokenを発行する
- `def read_startParentheses(line:list, index:int) -> tuple[dict, int]:`
- `def read_endParentheses(line:list, index:int) -> tuple[dict, int]:`
- `def read_absolute(line:list, index:int) -> tuple[dict,int]:`
- `def read_int(line:list, index:int) -> tuple[dict,int]:`
- `def read_round(line:list, index:int) -> tuple[dict,int]:`
(、)、abs、int、roundにそれぞれのtypeを示したtokenを発行する
### 計算をする
`def evaluate(tokens:list) -> int:`<br>
まず、abs,int,roundの処理、括弧の処理、乗法除法の処理を行った。こちらは、括弧の中身や乗法除法記号の前後のNUMBERなど該当する計算範囲を計算したのち、処理に関わる部分全てをまとめてNUMBERというtypeのtokenを発行した。括弧の中身を計算する部分と、乗法除法を計算して配列に戻す部分は別途関数を用意した。<br>
そして最後に、tokensの先頭から加法、減法の処理を行った。

## 工夫した点
- typeを判別し、tokenを発行し、計算をするという3つの部分に分けた。
  - tokenの発行部分を整理したり、事前に計算してtokenを書き換える部分を別の関数に書き換えることで、より綺麗になるかもしれない。
- 括弧の中身を計算する部分を関数にすることで、abs,int,roundの処理で重複してコードを書くことを防いだ。