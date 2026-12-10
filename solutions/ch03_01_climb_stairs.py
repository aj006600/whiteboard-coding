"""3.1 爬樓梯【必考】

有 n 階樓梯，每次可以走 1 階或 2 階，走到頂端共有幾種不同的走法？

範例：
    n = 1 → 1（1）
    n = 2 → 2（1+1、2）
    n = 3 → 3（1+1+1、1+2、2+1）
    n = 5 → 8

假設 n >= 1。
"""


# 解法一：照遞推式直接寫遞迴（會重複計算）
def climb_recursive(n):
    if n <= 2:
        return n
    return climb_recursive(n - 1) + climb_recursive(n - 2)


# 解法二：遞迴 + 記憶化（算過的存進 memo）
def climb_memo(n, memo=None):
    if memo is None:
        memo = {}
    if n <= 2:
        return n
    if n in memo:
        return memo[n]
    memo[n] = climb_memo(n - 1, memo) + climb_memo(n - 2, memo)
    return memo[n]


# 解法三：迴圈，從小算到大存進 list
def climb_list(n):
    if n <= 2:
        return n
    ways = [0] * (n + 1)
    ways[1] = 1
    ways[2] = 2
    for i in range(3, n + 1):
        ways[i] = ways[i - 1] + ways[i - 2]
    return ways[n]


# 解法四：只留最後兩個數字
def climb_two_vars(n):
    if n <= 2:
        return n
    a, b = 1, 2
    for i in range(3, n + 1):
        a, b = b, a + b
    return b
