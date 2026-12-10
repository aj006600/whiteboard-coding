"""3.1 爬樓梯【必考】

有 n 階樓梯，每次可以走 1 階或 2 階，走到頂端共有幾種不同的走法？

範例：
    n = 1 → 1（1）
    n = 2 → 2（1+1、2）
    n = 3 → 3（1+1+1、1+2、2+1）
    n = 5 → 8

假設 n >= 1。

講義：03-recursion.md
自我檢查：python3 scripts/check.py ch03_01
"""


def climb_recursive(n):
    """解法一：照遞推式直接寫遞迴（會重複計算）"""


def climb_memo(n, memo=None):
    """解法二：遞迴 + 記憶化（算過的存進 memo）"""


def climb_list(n):
    """解法三：迴圈，從小算到大存進 list"""


def climb_two_vars(n):
    """解法四：只留最後兩個數字"""
