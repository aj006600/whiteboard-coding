"""4.6 判斷回文數【常考】

判斷整數 x 正著讀和倒著讀是不是一樣。負數不是回文（"-121" 倒過來是 "121-"）。

範例：
    x = 121 → True
    x = 123 → False
    x = -121 → False
    x = 10 → False
    x = 0 → True
"""


# 用內建：轉成字串，跟反過來的字串比
def is_palindrome_num_str(x):
    if x < 0:
        return False
    s = str(x)
    return s == s[::-1]


# 不用內建：把整個數字反轉，跟原本的數字比
def is_palindrome_num_math(x):
    if x < 0:
        return False
    original = x
    reversed_num = 0
    while x > 0:
        reversed_num = reversed_num * 10 + x % 10
        x //= 10
    return reversed_num == original
