"""3.5 反轉整數與回文數【常考】

1. 反轉整數：把整數的位數倒過來，負數保留負號，反轉後開頭的 0 會消失。
2. 判斷回文數：判斷整數 x 正著讀和倒著讀是不是一樣。負數不是回文（"-121" 倒過來是 "121-"）。

範例：
    反轉 x = 123 → 321、-123 → -321、120 → 21、0 → 0
    回文 x = 121 → True、123 → False、-121 → False、10 → False、0 → True
"""


# 反轉整數，用內建：轉成字串再反轉
def reverse_int_str(x):
    sign = -1 if x < 0 else 1
    return sign * int(str(abs(x))[::-1])


# 反轉整數，不用內建：用 % 10 一位一位拿出來，接到答案後面
def reverse_int_math(x):
    sign = -1 if x < 0 else 1
    x = abs(x)
    result = 0
    while x > 0:
        result = result * 10 + x % 10
        x //= 10
    return sign * result


# 回文數，用內建：轉成字串，跟反過來的字串比
def is_palindrome_num_str(x):
    if x < 0:
        return False
    s = str(x)
    return s == s[::-1]


# 回文數，不用內建：把整個數字反轉，跟原本的數字比
def is_palindrome_num_math(x):
    if x < 0:
        return False
    original = x
    reversed_num = 0
    while x > 0:
        reversed_num = reversed_num * 10 + x % 10
        x //= 10
    return reversed_num == original
