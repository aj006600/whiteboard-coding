"""5.1 反轉字串【常考】

回傳把字串 s 前後反過來的新字串。

範例：
    s = "hello" → "olleh"
    s = "ab" → "ba"
    s = "a" → "a"
    s = "" → ""
"""


# 用內建：切片的 step 是 -1，從尾巴走到頭
def reverse_builtin(s):
    return s[::-1]


# 解法一：從最後一個字元往前，一個一個接起來
def reverse_loop(s):
    result = ""
    for i in range(len(s) - 1, -1, -1):
        result += s[i]
    return result


# 解法二：轉成 list，左右兩端交換往中間走，最後 join 接回字串
def reverse_two_pointers(s):
    chars = list(s)
    left, right = 0, len(chars) - 1
    while left < right:
        chars[left], chars[right] = chars[right], chars[left]
        left += 1
        right -= 1
    return "".join(chars)
