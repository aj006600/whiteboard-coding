"""0.1 從 1 加到 n【必考】

回傳 1 + 2 + ... + n。

範例：
    n = 4 → 10
    n = 1 → 1
    n = 0 → 0（一個數都不加）

假設 n >= 0。
"""


# 寫法一：迴圈
def sum_loop(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


# 寫法二：遞迴
def sum_recursive(n):
    if n == 0:
        return 0
    return n + sum_recursive(n - 1)
