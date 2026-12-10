"""5.2 判斷回文【常考】

判斷字串 s 正著讀和反著讀是不是完全一樣（大小寫、空白、標點都要一樣）。

範例：
    s = "racecar" → True
    s = "abba" → True
    s = "abc" → False
    s = "Aba" → False（大小寫不同）
    s = "" → True
"""


# 用內建：跟反轉後的自己比
def is_palindrome_builtin(s):
    return s == s[::-1]


# 解法一：左右兩個指標往中間比，一不一樣就回傳 False
def is_palindrome_two_pointers(s):
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True
