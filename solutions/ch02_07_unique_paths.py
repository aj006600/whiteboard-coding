"""2.7 走格子【常考】

m 列、n 欄的格子，從左上角走到右下角，每一步只能往右或往下，
回傳有幾種不同的走法。（LeetCode 62）

範例：
    m = 3, n = 7 → 28
    m = 3, n = 2 → 3（右下下、下右下、下下右）
    m = 3, n = 3 → 6
    m = 1, n = 1 → 1（起點就是終點）

假設 m >= 1、n >= 1。
"""


# 解法一：遞迴，paths(m, n) = paths(m - 1, n) + paths(m, n - 1)（會重複計算）
def unique_paths_recursive(m, n):
    if m == 1 or n == 1:
        return 1
    return unique_paths_recursive(m - 1, n) + unique_paths_recursive(m, n - 1)


# 解法二：二維表格，每格 = 上面 + 左邊
def unique_paths_table(m, n):
    grid = [[1] * n for _ in range(m)]
    for r in range(1, m):
        for c in range(1, n):
            grid[r][c] = grid[r - 1][c] + grid[r][c - 1]
    return grid[m - 1][n - 1]
