"""3.1 FizzBuzz【常考】

回傳 1 到 n 的字串 list：3 的倍數換成 "Fizz"，5 的倍數換成 "Buzz"，
同時是 3 和 5 的倍數換成 "FizzBuzz"，其他的放數字本身（轉成字串）。

範例：
    n = 5 → ["1", "2", "Fizz", "4", "Buzz"]
    n = 15 → 最後一個是 "FizzBuzz"
    n = 0 → []

變化題（同一個檔案）：
    is_leap_bool：判斷閏年，能被 4 整除是閏年，但能被 100 整除的不是，能被 400 整除的又是

講義：03-numbers.md
自我檢查：python3 scripts/check.py ch03_01
"""


def fizzbuzz_if(n):
    """解法一：if / elif，15 的倍數要最先判斷"""


def fizzbuzz_concat(n):
    """解法二：把字串接起來，規則變多也不用排順序"""


def is_leap_bool(year):
    """變化題：判斷閏年，一個布林運算式"""
