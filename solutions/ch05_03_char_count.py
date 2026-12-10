"""5.3 統計每個字元出現次數【常考】

回傳一個 dict：key 是字元，value 是它在 s 裡出現幾次。
大小寫視為不同字元，空白也算一個字元。

範例：
    s = "banana" → {"b": 1, "a": 3, "n": 2}
    s = "aA a" → {"a": 2, "A": 1, " ": 1}
    s = "" → {}
"""

from collections import Counter


# 用內建：Counter 幫你數好，再轉成一般的 dict
def char_count_counter(s):
    return dict(Counter(s))


# 解法一：自己用 dict 數，沒看過的字元從 0 開始
def char_count_dict(s):
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    return counts
