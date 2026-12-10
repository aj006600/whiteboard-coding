"""6.3 去除重複但保留順序【常考】

回傳一個新 list：每個值只留第一次出現的那個，順序和原本一樣。

範例：
    nums = [3, 1, 3, 2, 1] → [3, 1, 2]
    nums = [] → []
"""


# 用內建：dict 的 key 不會重複，而且保留放進去的順序
def dedupe_builtin(nums):
    return list(dict.fromkeys(nums))


# 解法一：放進結果前先檢查有沒有（in list 是 O(n)）
def dedupe_loop(nums):
    result = []
    for x in nums:
        if x not in result:
            result.append(x)
    return result


# 解法二：用 set 記住看過的（in set 是 O(1)）
def dedupe_set(nums):
    seen = set()
    result = []
    for x in nums:
        if x not in seen:
            seen.add(x)
            result.append(x)
    return result
