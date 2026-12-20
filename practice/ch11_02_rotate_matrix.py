"""11.2 順時針轉 90 度【常考】

給一個 n × n 的矩陣 matrix，把它順時針轉 90 度。（LeetCode 48）
rotate 要原地修改、不回傳；rotate_copy 回傳新的矩陣，原本的不動。

範例：
    1 2 3      7 4 1
    4 5 6  →   8 5 2
    7 8 9      9 6 3

    [[1, 2], [3, 4]] → [[3, 1], [4, 2]]

講義：11-matrix.md
自我檢查：python3 scripts/check.py ch11_02
"""


def rotate_copy(matrix):
    """最直覺：開一個新矩陣，(r, c) 搬到 (c, n - 1 - r)"""


def rotate(matrix):
    """解法：原地，先轉置，再把每一列左右反轉"""
