"""4.7 判斷閏年【常考】

規則（西元曆）：
    能被 4 整除是閏年，
    但能被 100 整除的不是，
    但能被 400 整除的又是。

範例：
    2024 → True
    2023 → False
    1900 → False（100 的倍數）
    2000 → True（400 的倍數）

講義：04-numbers.md
自我檢查：python3 scripts/check.py ch04_07
"""


def is_leap_if(year):
    """解法一：一層一層的 if，從最特殊的規則開始判斷"""


def is_leap_bool(year):
    """解法二：寫成一個布林運算式"""
