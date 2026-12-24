"""5.11 三數之和【加分】

找出 nums 裡所有「三個數加起來是 0」的組合，每個組合由小到大排好，
組合之間不能重複，整個答案也由小到大排好。（LeetCode 15）

範例：
    [-1, 0, 1, 2, -1, -4] → [[-1, -1, 2], [-1, 0, 1]]
    [0, 1, 1] → []
    [0, 0, 0, 0] → [[0, 0, 0]]
"""


# 最直覺：三層迴圈試所有組合，排好的 tuple 放進 set 去掉重複
def three_sum_brute(nums):
    found = set()
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if nums[i] + nums[j] + nums[k] == 0:
                    found.add(tuple(sorted((nums[i], nums[j], nums[k]))))
    return sorted(list(t) for t in found)


# 解法：排序後固定第一個數，剩下兩個用左右雙指標找；一樣的數字跳過，答案才不會重複
def three_sum(nums):
    nums = sorted(nums)
    result = []
    n = len(nums)
    for i in range(n - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        left, right = i + 1, n - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                result.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:
                    left += 1
    return result
