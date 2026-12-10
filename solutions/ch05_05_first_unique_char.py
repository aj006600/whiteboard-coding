"""5.5 找第一個不重複的字元【常考】

回傳 s 裡第一個只出現一次的字元；全部都有重複（或 s 是空字串）就回傳 None。

範例：
    s = "leetcode" → "l"
    s = "loveleetcode" → "v"
    s = "swiss" → "w"
    s = "aabb" → None
    s = "" → None
"""


# 解法一：每個字元都去數一次它出現幾次
def first_unique_brute(s):
    for ch in s:
        if s.count(ch) == 1:
            return ch
    return None


# 解法二：先整串數一遍，再照原本的順序找第一個次數是 1 的
def first_unique_count(s):
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in s:
        if counts[ch] == 1:
            return ch
    return None
