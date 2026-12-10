"""0.2 / 3.5 階乘【必考】

回傳 n! = 1 × 2 × ... × n，規定 0! = 1。

範例：
    n = 4 → 24
    n = 1 → 1
    n = 0 → 1

假設 n >= 0。
"""


# 寫法一：遞迴
def factorial_recursive(n):
    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)


# 寫法二：迴圈
def factorial_loop(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
