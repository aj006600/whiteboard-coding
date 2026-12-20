"""11.1 轉置矩陣【常考】

給一個 m × n 的矩陣 matrix，回傳它的轉置：原本第 r 列第 c 欄的數字，
要放到第 c 列第 r 欄。不一定是正方形。（LeetCode 867）

範例：
    [[1, 2, 3], [4, 5, 6]]（2 × 3）→ [[1, 4], [2, 5], [3, 6]]（3 × 2）
    [[1, 2], [3, 4]]               → [[1, 3], [2, 4]]
    []                             → []

講義：11-matrix.md
自我檢查：python3 scripts/check.py ch11_01
"""


def transpose_zip(matrix):
    """用內建：zip(*matrix) 一次拿每一列的第 c 個，剛好是第 c 欄"""


def transpose(matrix):
    """不用內建：先開好 cols × rows 的新矩陣，再一格一格填"""
