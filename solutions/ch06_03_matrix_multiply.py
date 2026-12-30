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
"""

import math


# 解法：三層迴圈，result[i][j] 是 a 的第 i 列和 b 的第 j 欄逐項相乘再加總
def matrix_multiply(a, b):
    if not a or not b or len(a[0]) != len(b):
        raise ValueError("a 的欄數要等於 b 的列數")
    n, m, p = len(a), len(b), len(b[0])
    result = [[0] * p for _ in range(n)]
    for i in range(n):
        for j in range(p):
            for k in range(m):
                result[i][j] += a[i][k] * b[k][j]
    return result


# 變化題：cosine similarity，內積 ÷ 兩個長度相乘
def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    return dot / (norm_a * norm_b)
