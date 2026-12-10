"""4.1 FizzBuzz【常考】

回傳 1 到 n 的字串 list：3 的倍數換成 "Fizz"，5 的倍數換成 "Buzz"，
同時是 3 和 5 的倍數換成 "FizzBuzz"，其他的放數字本身（轉成字串）。

範例：
    n = 5 → ["1", "2", "Fizz", "4", "Buzz"]
    n = 15 → 最後一個是 "FizzBuzz"
    n = 0 → []

講義：04-numbers.md
自我檢查：python3 scripts/check.py ch04_01
"""


def fizzbuzz_if(n):
    """解法一：if / elif，15 的倍數要最先判斷"""


def fizzbuzz_concat(n):
    """解法二：把字串接起來，規則變多也不用排順序"""
