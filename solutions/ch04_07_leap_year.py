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
"""


# 解法一：一層一層的 if，從最特殊的規則開始判斷
def is_leap_if(year):
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    if year % 4 == 0:
        return True
    return False


# 解法二：寫成一個布林運算式
def is_leap_bool(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
