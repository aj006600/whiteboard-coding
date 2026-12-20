"""11.3 螺旋走訪【常考】

給一個 m × n 的矩陣 matrix，照順時針螺旋的順序回傳所有元素。不一定是正方形。（LeetCode 54）

範例：
    [[1, 2, 3], [4, 5, 6], [7, 8, 9]]              → [1, 2, 3, 6, 9, 8, 7, 4, 5]
    [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]  → [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
    [[1, 2, 3]]                                    → [1, 2, 3]
    []                                             → []
"""


# 最直覺：照目前方向走，下一格超出範圍或走過了就右轉
def spiral_order_turn(matrix):
    if not matrix:
        return []
    rows, cols = len(matrix), len(matrix[0])
    seen = [[False] * cols for _ in range(rows)]
    dr = [0, 1, 0, -1]
    dc = [1, 0, -1, 0]
    result = []
    r = c = d = 0
    for _ in range(rows * cols):
        result.append(matrix[r][c])
        seen[r][c] = True
        nr, nc = r + dr[d], c + dc[d]
        if not (0 <= nr < rows and 0 <= nc < cols) or seen[nr][nc]:
            d = (d + 1) % 4
            nr, nc = r + dr[d], c + dc[d]
        r, c = nr, nc
    return result


# 解法：四個邊界 top、bottom、left、right，每走完一條邊就往內縮
def spiral_order(matrix):
    if not matrix:
        return []
    result = []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    while top <= bottom and left <= right:
        for c in range(left, right + 1):
            result.append(matrix[top][c])
        top += 1
        for r in range(top, bottom + 1):
            result.append(matrix[r][right])
        right -= 1
        if top <= bottom:
            for c in range(right, left - 1, -1):
                result.append(matrix[bottom][c])
            bottom -= 1
        if left <= right:
            for r in range(bottom, top - 1, -1):
                result.append(matrix[r][left])
            left += 1
    return result
