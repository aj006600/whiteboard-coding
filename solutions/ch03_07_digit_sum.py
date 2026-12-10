"""3.7 數字各位數加總【必考】

回傳整數 n 每一位數字的和，負數忽略負號。

範例：
    n = 1234 → 10
    n = 0 → 0
    n = -507 → 12
"""


# 用內建：轉成字串再一個一個加
def digit_sum_str(n):
    return sum(int(d) for d in str(abs(n)))


# 解法一：迴圈，用 % 10 取個位數、// 10 去掉個位數
def digit_sum_loop(n):
    n = abs(n)
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total


# 解法二：遞迴
def digit_sum_recursive(n):
    n = abs(n)
    if n < 10:
        return n
    return n % 10 + digit_sum_recursive(n // 10)
