"""10.1 長度 k 的子陣列最大和【常考】

給一個整數 list nums 和整數 k，回傳「長度剛好是 k 的連續子陣列」裡最大的和。
k 小於等於 0，或比 nums 的長度大時，回傳 None。

範例：
    [2, 1, 5, 1, 3, 2]，k = 3  →  9（5 + 1 + 3）
    [-3, -1, -2]，k = 2        →  -3（-1 + -2）
    [1, 2]，k = 3              →  None
    []，k = 1                  →  None
"""


# 最直覺：每一個長度 k 的視窗都重新加一次
def max_sum_brute(nums, k):
    if k <= 0 or k > len(nums):
        return None
    best = sum(nums[:k])
    for start in range(1, len(nums) - k + 1):
        best = max(best, sum(nums[start:start + k]))
    return best


# 解法：滑動視窗，加上右邊新進來的、減掉左邊剛離開的
def max_sum_window(nums, k):
    if k <= 0 or k > len(nums):
        return None
    window = sum(nums[:k])
    best = window
    for right in range(k, len(nums)):
        window += nums[right] - nums[right - k]
        best = max(best, window)
    return best
