"""3.8 1 到 n 的總和與奇偶數和【常考】

1. 回傳 1 + 2 + ... + n。
2. 回傳 (1 到 n 的奇數和, 1 到 n 的偶數和)。

範例：
    n = 10 → 總和 55，奇偶數和 (25, 30)
    n = 5 → 總和 15，奇偶數和 (9, 6)
    n = 0 → 總和 0，奇偶數和 (0, 0)

假設 n >= 0。
"""


# 總和，解法一：迴圈，目前的總和從 0 開始，依序加上 1 到 n
def sum_loop(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


# 總和，解法二：遞迴，1 加到 n =（1 加到 n - 1）+ n
def sum_recursive(n):
    if n == 0:
        return 0
    return n + sum_recursive(n - 1)


# 總和，解法三：公式 n × (n + 1) ÷ 2
def sum_formula(n):
    return n * (n + 1) // 2


# 奇偶數和，解法一：迴圈，用 % 2 分成兩堆
def odd_even_sums_loop(n):
    odd_sum = 0
    even_sum = 0
    for i in range(1, n + 1):
        if i % 2 == 1:
            odd_sum += i
        else:
            even_sum += i
    return odd_sum, even_sum


# 奇偶數和，解法二：公式，前 k 個奇數和是 k²、前 m 個偶數和是 m × (m + 1)
def odd_even_sums_formula(n):
    odd_count = (n + 1) // 2
    even_count = n // 2
    return odd_count * odd_count, even_count * (even_count + 1)
