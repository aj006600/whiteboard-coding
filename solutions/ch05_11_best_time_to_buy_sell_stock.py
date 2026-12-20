"""5.11 買賣股票的最佳時機【常考】

prices[i] 是第 i 天的股價。只能買一次、賣一次，而且要先買才能賣。
回傳最多能賺多少；怎麼買賣都賺不到錢就回傳 0。（LeetCode 121）

範例：
    [7, 1, 5, 3, 6, 4] → 5（第 2 天用 1 買、第 5 天用 6 賣）
    [7, 6, 4, 3, 1] → 0（一路跌，不買）
    [] → 0
"""


# 最直覺：每一天買、之後的每一天賣，全部試過
def max_profit_brute(prices):
    best = 0
    for i in range(len(prices)):
        for j in range(i + 1, len(prices)):
            best = max(best, prices[j] - prices[i])
    return best


# 解法：走一次，記住到今天為止最低的價格，今天賣的利潤 = 今天的價格 - 最低價
def max_profit(prices):
    lowest = float("inf")
    best = 0
    for p in prices:
        lowest = min(lowest, p)
        best = max(best, p - lowest)
    return best
