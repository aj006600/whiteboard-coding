"""3.6 次方【必考】

不用 ** 和 pow()，回傳 base 的 exp 次方。

範例：
    base = 2, exp = 10 → 1024
    base = 3, exp = 0 → 1
    base = -2, exp = 3 → -8

假設 exp 是 >= 0 的整數。
"""


# 用內建：面試官沒禁止時最簡單
def power_builtin(base, exp):
    return base ** exp


# 解法一：迴圈乘 exp 次
def power_loop(base, exp):
    result = 1
    for _ in range(exp):
        result *= base
    return result


# 解法二：快速冪，次方每次減半
def power_fast(base, exp):
    if exp == 0:
        return 1
    half = power_fast(base, exp // 2)
    if exp % 2 == 0:
        return half * half
    return half * half * base
