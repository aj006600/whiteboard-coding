"""5.4 判斷兩個字串是否為相同字母重排【常考】

判斷 a 和 b 是不是用完全一樣的字元（每個字元的個數也一樣）排出來的，
也就是 anagram。大小寫視為不同字元。

範例：
    a = "listen", b = "silent" → True
    a = "rat", b = "car" → False
    a = "aab", b = "abb" → False（字母種類一樣，但個數不同）
    a = "", b = "" → True
"""


# 解法一：排序之後應該一模一樣
def is_anagram_sorted(a, b):
    return sorted(a) == sorted(b)


# 解法二：用 a 數每個字元的次數，再用 b 一個一個扣回去
def is_anagram_count(a, b):
    if len(a) != len(b):
        return False
    counts = {}
    for ch in a:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in b:
        if counts.get(ch, 0) == 0:
            return False
        counts[ch] -= 1
    return True
