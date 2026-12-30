"""6.3 矩陣乘法（不用 numpy）【常考】

a 是 n × m、b 是 m × p，不用 numpy，回傳乘積 a × b（n × p）。
a 的欄數不等於 b 的列數（或有一個是空的）時，raise ValueError。

範例：
    a = [[1, 2, 3], [4, 5, 6]]，b = [[7, 8], [9, 10], [11, 12]]
        → [[58, 64], [139, 154]]
    a = [[1, 2], [3, 4]]，b = [[1, 0], [0, 1]]  → [[1, 2], [3, 4]]
    a 是 2 × 3，b 是 2 × 2                       → ValueError

變化題（同一個檔案）：
    cosine_similarity：兩個一樣長的向量的 cosine similarity，內積 ÷ 兩個長度相乘

講義：06-matrix.md
自我檢查：python3 scripts/check.py ch06_03
"""


def matrix_multiply(a, b):
    """解法：三層迴圈，result[i][j] 是 a 的第 i 列和 b 的第 j 欄逐項相乘再加總"""


def cosine_similarity(a, b):
    """變化題：cosine similarity，內積 ÷ 兩個長度相乘"""
