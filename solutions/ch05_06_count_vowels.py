"""5.6 計算母音個數【常考】

回傳 s 裡母音（a、e、i、o、u，大小寫都算）的個數。

範例：
    s = "hello" → 2
    s = "Hello World" → 3
    s = "AEIOU" → 5
    s = "rhythm" → 0
    s = "" → 0
"""


# 解法一：一個一個字元檢查是不是母音
def count_vowels_loop(s):
    count = 0
    for ch in s:
        if ch in "aeiouAEIOU":
            count += 1
    return count


# 用內建：先轉小寫，再用 sum 數符合條件的字元
def count_vowels_builtin(s):
    return sum(1 for ch in s.lower() if ch in "aeiou")
