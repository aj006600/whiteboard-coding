"""2.5 打家劫舍【常考】

nums[i] 是第 i 間房子裡的錢。相鄰的兩間不能都偷（會觸發警報），
回傳一個晚上最多能偷到多少錢。（LeetCode 198）

範例：
    [1, 2, 3, 1] → 4（偷第 0、2 間：1 + 3）
    [2, 7, 9, 3, 1] → 12（偷第 0、2、4 間：2 + 9 + 1）
    [2, 1, 1, 2] → 4（偷頭尾：2 + 2，中間連跳兩間）
    [] → 0

假設每間的錢都 >= 0。
"""


# 解法一：遞迴，best(k) = 前 k 間房子最多能偷多少（會重複計算）
def rob_recursive(nums):
    def best(k):
        if k == 0:
            return 0
        if k == 1:
            return nums[0]
        return max(best(k - 1), best(k - 2) + nums[k - 1])
    return best(len(nums))


# 解法二：遞迴 + 記憶化（算過的存進 memo）
def rob_memo(nums):
    memo = {}

    def best(k):
        if k == 0:
            return 0
        if k == 1:
            return nums[0]
        if k not in memo:
            memo[k] = max(best(k - 1), best(k - 2) + nums[k - 1])
        return memo[k]
    return best(len(nums))


# 解法三：迴圈，從小算到大存進 list
def rob_list(nums):
    n = len(nums)
    if n == 0:
        return 0
    dp = [0] * (n + 1)
    dp[1] = nums[0]
    for k in range(2, n + 1):
        dp[k] = max(dp[k - 1], dp[k - 2] + nums[k - 1])
    return dp[n]


# 解法四：只留兩個變數，a 是 best(k - 2)、b 是 best(k - 1)
def rob_two_vars(nums):
    a, b = 0, 0
    for x in nums:
        a, b = b, max(b, a + x)
    return b
