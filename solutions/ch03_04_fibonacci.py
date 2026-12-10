"""3.4 費氏數列【必考】

回傳第 n 個費氏數：F(0) = 0、F(1) = 1，之後每一項是前兩項的和。

範例：
    n = 0 → 0
    n = 1 → 1
    n = 6 → 8（0, 1, 1, 2, 3, 5, 8）
    n = 10 → 55

假設 n >= 0。
"""


# 解法一：照定義寫遞迴
def fib_recursive(n):
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


# 解法二：迴圈，只留最後兩個數字
def fib_loop(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
