"""2.1 爬樓梯與費氏數列【必考】

1. 爬樓梯：有 n 階樓梯，每次可以走 1 階或 2 階，走到頂端共有幾種不同的走法？
2. 費氏數列：回傳第 n 個費氏數：F(0) = 0、F(1) = 1，之後每一項是前兩項的和。

範例：
    爬樓梯 n = 1 → 1（1）
    爬樓梯 n = 2 → 2（1+1、2）
    爬樓梯 n = 3 → 3（1+1+1、1+2、2+1）
    爬樓梯 n = 5 → 8
    費氏 n = 0 → 0、n = 1 → 1、n = 6 → 8、n = 10 → 55

假設爬樓梯 n >= 1，費氏 n >= 0。

變化題（同一個檔案）：
    climb3_recursive、climb3_list：一次可以走 1、2 或 3 階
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


# 費氏數列，解法一：照定義寫遞迴
def fib_recursive(n):
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


# 費氏數列，解法二：迴圈，只留最後兩個數字
def fib_loop(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


# 變化 1：一次可以走 1、2 或 3 階，遞迴（剛好走到 0 算 1 種，走過頭算 0 種）
def climb3_recursive(n):
    if n == 0:
        return 1
    if n < 0:
        return 0
    return climb3_recursive(n - 1) + climb3_recursive(n - 2) + climb3_recursive(n - 3)


# 變化 1：迴圈，每一階加總「從哪幾階可以跨上來」
def climb3_list(n):
    ways = [0] * (n + 1)
    ways[0] = 1
    for i in range(1, n + 1):
        for step in (1, 2, 3):
            if i - step >= 0:
                ways[i] += ways[i - step]
    return ways[n]
