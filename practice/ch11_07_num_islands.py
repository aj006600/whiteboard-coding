"""11.7 島嶼數量【加分】

grid 是只有 1（陸地）和 0（水）的二維 list。上下左右相連的陸地算同一座島，
回傳有幾座島。（LeetCode 200；LeetCode 給的是字串 "1"、"0"，這裡用整數。）

範例：
    1 1 0 0 0
    1 1 0 0 0
    0 0 1 0 0
    0 0 0 1 1     → 3

    []            → 0

講義：11-bonus.md
自我檢查：python3 scripts/check.py ch11_07
"""


def num_islands_dfs(grid):
    """解法一：DFS（遞迴），遇到沒走過的陸地就 +1，再把整座島標成走過"""


def num_islands_bfs(grid):
    """解法二：BFS（queue），一樣是遇到新的陸地就 +1，用 queue 一圈一圈標出整座島"""
