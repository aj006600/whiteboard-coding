"""11.4 排列組合的遞迴：全排列【加分】

給一個沒有重複數字的 list，回傳所有排列（順序不同算不同）。

範例：
    [1, 2, 3] → [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    [1] → [[1]]
    [] → [[]]（什麼都不放，也算一種排法）
"""

from itertools import permutations


# 用內建：itertools.permutations
def permutations_builtin(nums):
    return [list(p) for p in permutations(nums)]


# 解法一：每次挑一個當第一個，剩下的遞迴排
def permutations_recursive(nums):
    if len(nums) <= 1:
        return [nums[:]]
    result = []
    for i in range(len(nums)):
        rest = nums[:i] + nums[i + 1:]
        for p in permutations_recursive(rest):
            result.append([nums[i]] + p)
    return result


# 解法二：回溯，path 一路往下放、回來時拿掉
def permutations_backtrack(nums):
    result = []
    path = []
    used = [False] * len(nums)

    def backtrack():
        if len(path) == len(nums):
            result.append(path[:])
            return
        for i in range(len(nums)):
            if used[i]:
                continue
            used[i] = True
            path.append(nums[i])
            backtrack()
            path.pop()
            used[i] = False

    backtrack()
    return result
