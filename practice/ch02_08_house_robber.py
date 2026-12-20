"""2.8 打家劫舍【常考】

nums[i] 是第 i 間房子裡的錢。相鄰的兩間不能都偷（會觸發警報），
回傳一個晚上最多能偷到多少錢。（LeetCode 198）

範例：
    [1, 2, 3, 1] → 4（偷第 0、2 間：1 + 3）
    [2, 7, 9, 3, 1] → 12（偷第 0、2、4 間：2 + 9 + 1）
    [2, 1, 1, 2] → 4（偷頭尾：2 + 2，中間連跳兩間）
    [] → 0

假設每間的錢都 >= 0。

講義：02-recursion.md
自我檢查：python3 scripts/check.py ch02_08
"""


def rob_recursive(nums):
    """解法一：遞迴，best(k) = 前 k 間房子最多能偷多少（會重複計算）"""


def rob_memo(nums):
    """解法二：遞迴 + 記憶化（算過的存進 memo）"""


def rob_list(nums):
    """解法三：迴圈，從小算到大存進 list"""


def rob_two_vars(nums):
    """解法四：只留兩個變數，a 是 best(k - 2)、b 是 best(k - 1)"""
