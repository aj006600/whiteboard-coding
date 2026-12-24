"""2.7 零錢兌換【常考】

coins 是硬幣的面額（每種都有無限多個），回傳湊出 amount 最少要幾個硬幣；
湊不出來回傳 -1。（LeetCode 322）

範例：
    coins = [1, 2, 5], amount = 11 → 3（5 + 5 + 1）
    coins = [1, 3, 4], amount = 6 → 2（3 + 3）
    coins = [2], amount = 3 → -1
    coins = [1], amount = 0 → 0

假設面額都是正整數，amount >= 0。
"""


# 解法一：遞迴，fewest(a) = 1 + min(fewest(a - c))（會重複計算）
def coin_change_recursive(coins, amount):
    def fewest(a):
        if a == 0:
            return 0
        best = float("inf")
        for c in coins:
            if c <= a:
                best = min(best, fewest(a - c) + 1)
        return best
    answer = fewest(amount)
    return answer if answer != float("inf") else -1


# 解法二：遞迴 + 記憶化
def coin_change_memo(coins, amount):
    memo = {}

    def fewest(a):
        if a == 0:
            return 0
        if a not in memo:
            best = float("inf")
            for c in coins:
                if c <= a:
                    best = min(best, fewest(a - c) + 1)
            memo[a] = best
        return memo[a]
    answer = fewest(amount)
    return answer if answer != float("inf") else -1


# 解法三：迴圈，dp[a] = 湊出 a 最少幾個硬幣，從 0 算到 amount
def coin_change(coins, amount):
    dp = [0] + [float("inf")] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return dp[amount] if dp[amount] != float("inf") else -1
