"""4.1 反轉字串與陣列【常考】

1. 反轉字串：回傳把字串 s 前後反過來的新字串。
2. 反轉陣列：把 list nums 前後顛倒，不用內建、原地修改，不回傳。

範例：
    s = "hello" → "olleh"、"ab" → "ba"、"a" → "a"、"" → ""
    nums = [1, 2, 3, 4, 5] → [5, 4, 3, 2, 1]、[] → []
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


# 陣列，不用內建：原地修改，左右兩端交換往中間走
def reverse_array_in_place(nums):
    left, right = 0, len(nums) - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1
