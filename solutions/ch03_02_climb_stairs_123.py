"""3.2 爬樓梯變化：一次可以走 1、2 或 3 階【必考】

有 n 階樓梯，每次可以走 1、2 或 3 階，走到頂端有幾種走法？

範例：
    n = 1 → 1
    n = 2 → 2（1+1、2）
    n = 3 → 4（1+1+1、1+2、2+1、3）
    n = 4 → 7
    n = 5 → 13

假設 n >= 1。
"""


# 解法一：遞迴（剛好走到 0 算 1 種，走過頭算 0 種）
def climb3_recursive(n):
    if n == 0:
        return 1
    if n < 0:
        return 0
    return climb3_recursive(n - 1) + climb3_recursive(n - 2) + climb3_recursive(n - 3)


# 解法二：迴圈，每一階加總「從哪幾階可以跨上來」
def climb3_list(n):
    ways = [0] * (n + 1)
    ways[0] = 1
    for i in range(1, n + 1):
        for step in (1, 2, 3):
            if i - step >= 0:
                ways[i] += ways[i - step]
    return ways[n]


# 解法三：只留最後三個數字
def climb3_three_vars(n):
    if n <= 2:
        return n
    a, b, c = 1, 1, 2
    for i in range(3, n + 1):
        a, b, c = b, c, a + b + c
    return c
