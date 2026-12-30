"""3.3 最大公因數與最小公倍數【常考】

gcd(a, b)：同時整除 a 和 b 的最大整數。
lcm(a, b)：同時是 a 和 b 倍數的最小正整數（有一個是 0 時回傳 0）。

範例：
    gcd(12, 18) → 6
    lcm(4, 6) → 12
    gcd(7, 5) → 1
    gcd(0, 5) → 5

假設 a、b 都 >= 0。
"""

import math


# 最大公因數：輾轉相除法
def gcd_euclid(a, b):
    while b != 0:
        a, b = b, a % b
    return a


# 最小公倍數：a × b ÷ gcd，先除再乘避免數字變太大
def lcm(a, b):
    if a == 0 or b == 0:
        return 0
    return a // gcd_euclid(a, b) * b
