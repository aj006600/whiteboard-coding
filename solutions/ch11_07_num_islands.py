"""11.7 島嶼數量【加分】

grid 是只有 1（陸地）和 0（水）的二維 list。上下左右相連的陸地算同一座島，
回傳有幾座島。（LeetCode 200；LeetCode 給的是字串 "1"、"0"，這裡用整數。）

範例：
    1 1 0 0 0
    1 1 0 0 0
    0 0 1 0 0
    0 0 0 1 1     → 3

    []            → 0
"""

from collections import deque


# 解法一：DFS（遞迴），遇到沒走過的陸地就 +1，再把整座島標成走過
def num_islands_dfs(grid):
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    seen = set()

    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return
        if grid[r][c] == 0 or (r, c) in seen:
            return
        seen.add((r, c))
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1 and (r, c) not in seen:
                count += 1
                dfs(r, c)
    return count


# 解法二：BFS（queue），一樣是遇到新的陸地就 +1，用 queue 一圈一圈標出整座島
def num_islands_bfs(grid):
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    seen = set()
    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 0 or (r, c) in seen:
                continue
            count += 1
            seen.add((r, c))
            queue = deque([(r, c)])
            while queue:
                cr, cc = queue.popleft()
                for nr, nc in ((cr + 1, cc), (cr - 1, cc), (cr, cc + 1), (cr, cc - 1)):
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1 and (nr, nc) not in seen:
                        seen.add((nr, nc))
                        queue.append((nr, nc))
    return count
