"""2.10 走格子【常考】

m 列、n 欄的格子，從左上角走到右下角，每一步只能往右或往下，
回傳有幾種不同的走法。（LeetCode 62）

範例：
    m = 3, n = 7 → 28
    m = 3, n = 2 → 3（右下下、下右下、下下右）
    m = 3, n = 3 → 6
    m = 1, n = 1 → 1（起點就是終點）

假設 m >= 1、n >= 1。

講義：02-recursion.md
自我檢查：python3 scripts/check.py ch02_10
"""


def unique_paths_recursive(m, n):
    """解法一：遞迴，paths(m, n) = paths(m - 1, n) + paths(m, n - 1)（會重複計算）"""


def unique_paths_memo(m, n, memo=None):
    """解法二：遞迴 + 記憶化（算過的存進 memo）"""


def unique_paths_table(m, n):
    """解法三：二維表格，每格 = 上面 + 左邊"""


def unique_paths_row(m, n):
    """解法四：只留一列，row[c] 加上左邊就是新的一列"""
