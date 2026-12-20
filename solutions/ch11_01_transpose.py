"""11.1 轉置矩陣【常考】

給一個 m × n 的矩陣 matrix，回傳它的轉置：原本第 r 列第 c 欄的數字，
要放到第 c 列第 r 欄。不一定是正方形。（LeetCode 867）

範例：
    [[1, 2, 3], [4, 5, 6]]（2 × 3）→ [[1, 4], [2, 5], [3, 6]]（3 × 2）
    [[1, 2], [3, 4]]               → [[1, 3], [2, 4]]
    []                             → []
"""


# 用內建：zip(*matrix) 一次拿每一列的第 c 個，剛好是第 c 欄
def transpose_zip(matrix):
    return [list(row) for row in zip(*matrix)]


# 不用內建：先開好 cols × rows 的新矩陣，再一格一格填
def transpose(matrix):
    if not matrix:
        return []
    rows, cols = len(matrix), len(matrix[0])
    result = [[0] * rows for _ in range(cols)]
    for r in range(rows):
        for c in range(cols):
            result[c][r] = matrix[r][c]
    return result
