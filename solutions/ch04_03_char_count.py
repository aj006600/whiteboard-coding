"""4.3 統計每個字元出現次數【常考】

回傳一個 dict：key 是字元，value 是它在 s 裡出現幾次。
大小寫視為不同字元，空白也算一個字元。

範例：
    s = "banana" → {"b": 1, "a": 3, "n": 2}
    s = "aA a" → {"a": 2, "A": 1, " ": 1}
    s = "" → {}

變化題（同一個檔案）：
    count_vowels_loop：回傳 s 裡母音（a、e、i、o、u，大小寫都算）的個數
"""


# 解法：自己用 dict 數，沒看過的字元從 0 開始
def char_count_dict(s):
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    return counts


# 變化題：計算母音個數，一個一個字元檢查
def count_vowels_loop(s):
    count = 0
    for ch in s:
        if ch in "aeiouAEIOU":
            count += 1
    return count
