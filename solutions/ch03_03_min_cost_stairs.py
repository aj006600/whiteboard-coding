"""3.3 爬樓梯變化：每階有成本，求最小成本【加分】

cost[i] 是踩上第 i 階要付的錢。可以從第 0 階或第 1 階開始，
每次走 1 或 2 階，要走到頂端（最後一階再往上一步）。最少要付多少錢？

範例：
    cost = [10, 15, 20] → 15（從第 1 階開始，付 15，跨 2 階到頂）
    cost = [1, 100, 1, 1, 1, 100, 1, 1, 100, 1] → 6

假設 len(cost) >= 2，每個 cost 都 >= 0。
"""


# 解法一：list 存「站到第 i 個位置的最小花費」
def min_cost_list(cost):
    n = len(cost)
    best = [0] * (n + 1)
    for i in range(2, n + 1):
        best[i] = min(best[i - 1] + cost[i - 1], best[i - 2] + cost[i - 2])
    return best[n]


# 解法二：只留最後兩個數字
def min_cost_two_vars(cost):
    a, b = 0, 0
    for i in range(2, len(cost) + 1):
        a, b = b, min(b + cost[i - 1], a + cost[i - 2])
    return b
