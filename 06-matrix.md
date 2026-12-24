# 第 6 章 二維陣列和矩陣【常考】

| # | 題目 | 優先級 |
|---|---|---|
| 6.1 | [轉置矩陣](#61-轉置矩陣常考) | 【常考】 |
| 6.2 | [順時針轉 90 度](#62-順時針轉-90-度常考) | 【常考】 |
| 6.3 | [螺旋走訪](#63-螺旋走訪常考) | 【常考】 |
| 6.4 | [矩陣乘法（不用 numpy）](#64-矩陣乘法不用-numpy常考) | 【常考】 |

---

## 6.1 轉置矩陣【常考】

<!-- solution: ch06_01_transpose -->

> 練習：[`practice/ch06_01_transpose.py`](practice/ch06_01_transpose.py) · 自我檢查：`python3 scripts/check.py ch06_01`

### 題目

給一個 m × n 的矩陣 `matrix`，回傳它的轉置：原本第 r 列第 c 欄的數字，要放到第 c 列第 r 欄。不一定是正方形。（LeetCode 867）

| 輸入 | 輸出 |
|---|---|
| `[[1, 2, 3], [4, 5, 6]]`（2 × 3） | `[[1, 4], [2, 5], [3, 6]]`（3 × 2） |
| `[[1, 2], [3, 4]]` | `[[1, 3], [2, 4]]` |
| `[]` | `[]` |

<details>
<summary>解法</summary>

**用內建：`zip`**（O(m × n) 時間、O(m × n) 空間）

```python
def transpose_zip(matrix):
    return [list(row) for row in zip(*matrix)]
```

**不用內建：先開好新矩陣，再一格一格填**（面試的主解；O(m × n) 時間、O(m × n) 空間）

```python
def transpose(matrix):
    if not matrix:
        return []
    rows, cols = len(matrix), len(matrix[0])
    result = [[0] * rows for _ in range(cols)]
    for r in range(rows):
        for c in range(cols):
            result[c][r] = matrix[r][c]
    return result
```

```python
for matrix in ([[1, 2, 3], [4, 5, 6]], [[1, 2], [3, 4]], []):
    print(transpose_zip(matrix), transpose(matrix))
```

<!-- output -->
```text
[[1, 4], [2, 5], [3, 6]] [[1, 4], [2, 5], [3, 6]]
[[1, 3], [2, 4]] [[1, 3], [2, 4]]
[] []
```
<!-- /output -->

</details>

---

## 6.2 順時針轉 90 度【常考】

<!-- solution: ch06_02_rotate_matrix -->

> 練習：[`practice/ch06_02_rotate_matrix.py`](practice/ch06_02_rotate_matrix.py) · 自我檢查：`python3 scripts/check.py ch06_02`

### 題目

給一個 n × n 的矩陣 `matrix`，**原地**順時針轉 90 度，不回傳。（LeetCode 48）

```text
1 2 3      7 4 1
4 5 6  →   8 5 2
7 8 9      9 6 3
```

| 輸入 | 轉完之後的 `matrix` |
|---|---|
| `[[1, 2, 3], [4, 5, 6], [7, 8, 9]]` | `[[7, 4, 1], [8, 5, 2], [9, 6, 3]]` |
| `[[1, 2], [3, 4]]` | `[[3, 1], [4, 2]]` |

<details>
<summary>解法</summary>

**最直覺：開一個新矩陣**（O(n²) 時間、O(n²) 空間）

```python
def rotate_copy(matrix):
    n = len(matrix)
    result = [[0] * n for _ in range(n)]
    for r in range(n):
        for c in range(n):
            result[c][n - 1 - r] = matrix[r][c]
    return result
```

**解法：原地，先轉置再左右反轉**（面試的主解；O(n²) 時間、O(1) 空間）

```python
def rotate(matrix):
    n = len(matrix)
    for r in range(n):
        for c in range(r + 1, n):
            matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
    for row in matrix:
        row.reverse()
```

```python
m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(rotate_copy(m))
print(rotate(m))
for row in m:
    print(row)
```

<!-- output -->
```text
[[7, 4, 1], [8, 5, 2], [9, 6, 3]]
None
[7, 4, 1]
[8, 5, 2]
[9, 6, 3]
```
<!-- /output -->

</details>

---

## 6.3 螺旋走訪【常考】

<!-- solution: ch06_03_spiral_order -->

> 練習：[`practice/ch06_03_spiral_order.py`](practice/ch06_03_spiral_order.py) · 自我檢查：`python3 scripts/check.py ch06_03`

### 題目

給一個 m × n 的矩陣 `matrix`，照順時針螺旋的順序（從左上角往右走，碰到邊就右轉，一圈一圈往內），回傳所有元素。不一定是正方形。（LeetCode 54）

```text
 1  2  3  4
 5  6  7  8     →  [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
 9 10 11 12
```

| 輸入 | 輸出 |
|---|---|
| `[[1, 2, 3], [4, 5, 6], [7, 8, 9]]` | `[1, 2, 3, 6, 9, 8, 7, 4, 5]` |
| `[[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]` | `[1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]` |
| `[[1, 2, 3]]` | `[1, 2, 3]` |
| `[]` | `[]` |

<details>
<summary>解法</summary>

**最直覺：撞到邊界或走過的格子就右轉**（O(m × n) 時間、O(m × n) 空間）

```python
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
```

**解法：四個邊界往內縮**（面試的主解；O(m × n) 時間、O(1) 額外 空間）

```python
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
```

```python
cases = [
    [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
    [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]],
    [[1, 2, 3]],
    [[1], [2], [3]],
    [],
]
for matrix in cases:
    print(spiral_order(matrix), spiral_order_turn(matrix) == spiral_order(matrix))
```

<!-- output -->
```text
[1, 2, 3, 6, 9, 8, 7, 4, 5] True
[1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7] True
[1, 2, 3] True
[1, 2, 3] True
[] True
```
<!-- /output -->

</details>

---

## 6.4 矩陣乘法（不用 numpy）【常考】

<!-- solution: ch06_04_matrix_multiply -->

> 練習：[`practice/ch06_04_matrix_multiply.py`](practice/ch06_04_matrix_multiply.py) · 自我檢查：`python3 scripts/check.py ch06_04`

### 題目

給兩個矩陣 `a`（n × m）和 `b`（m × p），不用 numpy，回傳乘積 `a × b`（n × p）。`a` 的欄數不等於 `b` 的列數（或有一個是空的）時，raise `ValueError`。

| 輸入 | 輸出 |
|---|---|
| `a = [[1, 2, 3], [4, 5, 6]]`（2 × 3），`b = [[7, 8], [9, 10], [11, 12]]`（3 × 2） | `[[58, 64], [139, 154]]`（2 × 2） |
| `a = [[1, 2], [3, 4]]`，`b = [[1, 0], [0, 1]]`（單位矩陣） | `[[1, 2], [3, 4]]` |
| `a` 是 2 × 3，`b` 是 2 × 2 | `ValueError` |

結果的第 i 列第 j 欄，是 `a` 的第 i 列和 `b` 的第 j 欄**對應位置相乘再加起來**（內積）。例如左上角的 58 = 1 × 7 + 2 × 9 + 3 × 11。

<details>
<summary>解法</summary>

**解法一：三層迴圈**（面試的主解；O(n × m × p) 時間、O(n × p) 空間）

```python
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
```

**解法二：`zip` 拿到 `b` 的每一欄，再做內積**（O(n × m × p) 時間、O(n × p + m × p) 空間）

```python
def matrix_multiply_zip(a, b):
    if not a or not b or len(a[0]) != len(b):
        raise ValueError("a 的欄數要等於 b 的列數")
    cols_b = list(zip(*b))
    return [[sum(x * y for x, y in zip(row, col)) for col in cols_b] for row in a]
```

```python
a = [[1, 2, 3], [4, 5, 6]]
b = [[7, 8], [9, 10], [11, 12]]
print(matrix_multiply(a, b))
print(matrix_multiply_zip(a, b))
print(matrix_multiply(b, a))
print(matrix_multiply([[1, 2], [3, 4]], [[1, 0], [0, 1]]))
```

<!-- output -->
```text
[[58, 64], [139, 154]]
[[58, 64], [139, 154]]
[[39, 54, 69], [49, 68, 87], [59, 82, 105]]
[[1, 2], [3, 4]]
```
<!-- /output -->

<!-- verify: error ValueError -->

```python
print(matrix_multiply([[1, 2, 3], [4, 5, 6]], [[1, 0], [0, 1]]))
```

<!-- output -->
```text
ValueError: a 的欄數要等於 b 的列數
```
<!-- /output -->

</details>
