# 第 6 章 二維陣列和矩陣【常考】

| # | 題目 | 優先級 |
|---|---|---|
| 6.1 | [轉置矩陣](#61-轉置矩陣常考) | 【常考】 |
| 6.2 | [順時針轉 90 度](#62-順時針轉-90-度常考) | 【常考】 |
| 6.3 | [矩陣乘法（不用 numpy）](#63-矩陣乘法不用-numpy常考) | 【常考】 |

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
<summary>思路</summary>

- **規律**：原本第 r 列第 c 欄，放到新的第 c 列第 r 欄：`result[c][r] = matrix[r][c]`。原本 rows × cols，新的是 cols × rows，先開好再一格一格填。
- **用內建**：`[list(row) for row in zip(*matrix)]`，`zip` 每次從每一列各拿一個，第 c 次拿到的剛好是第 c 欄。
- **最常見的錯**：用 `[[0] * rows] * cols` 開新矩陣，每一列其實是同一個 list，改一格整欄都跟著變；要寫 `[[0] * rows for _ in range(cols)]`。

</details>

<details>
<summary>解法</summary>

**解法：先開好新矩陣，再一格一格填**（O(m × n) 時間、O(m × n) 空間）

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

print(transpose([[1, 2, 3], [4, 5, 6]]), transpose([[1, 2], [3, 4]]))
```

<!-- output -->
```text
[[1, 4], [2, 5], [3, 6]] [[1, 3], [2, 4]]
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
<summary>思路</summary>

- **規律**：原本的 `(r, c)` 轉完會到 `(c, n - 1 - r)`，第一列會變成最右邊那一欄。開新矩陣照這個公式搬，最直覺。
- **原地**：順時針 90 度 = 先轉置（沿左上到右下的對角線交換），再把每一列左右反轉。
- **最常見的錯**：轉置時內層 `c` 從 0 開始，每一對換了兩次等於沒換，`c` 要從 `r + 1` 開始；兩步順序反過來（先反轉再轉置）會變成逆時針。

</details>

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

print(rotate_copy([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
```

<!-- output -->
```text
[[7, 4, 1], [8, 5, 2], [9, 6, 3]]
```
<!-- /output -->

**解法：原地，先轉置再左右反轉**（面試的主解；O(n²) 時間、O(1) 空間）

```python
def rotate(matrix):
    n = len(matrix)
    for r in range(n):
        for c in range(r + 1, n):
            matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
    for row in matrix:
        row.reverse()

m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(rotate(m), m)
```

<!-- output -->
```text
None [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
```
<!-- /output -->

</details>

---

## 6.3 矩陣乘法（不用 numpy）【常考】

<!-- solution: ch06_03_matrix_multiply -->

> 練習：[`practice/ch06_03_matrix_multiply.py`](practice/ch06_03_matrix_multiply.py) · 自我檢查：`python3 scripts/check.py ch06_03`

### 題目

給兩個矩陣 `a`（n × m）和 `b`（m × p），不用 numpy，回傳乘積 `a × b`（n × p）。`a` 的欄數不等於 `b` 的列數（或有一個是空的）時，raise `ValueError`。

| 輸入 | 輸出 |
|---|---|
| `a = [[1, 2, 3], [4, 5, 6]]`（2 × 3），`b = [[7, 8], [9, 10], [11, 12]]`（3 × 2） | `[[58, 64], [139, 154]]`（2 × 2） |
| `a = [[1, 2], [3, 4]]`，`b = [[1, 0], [0, 1]]`（單位矩陣） | `[[1, 2], [3, 4]]` |
| `a` 是 2 × 3，`b` 是 2 × 2 | `ValueError` |

結果的第 i 列第 j 欄，是 `a` 的第 i 列和 `b` 的第 j 欄**對應位置相乘再加起來**（內積）。例如左上角的 58 = 1 × 7 + 2 × 9 + 3 × 11。

變化題：不用 numpy，算兩個向量的 cosine similarity（AI 應用常拿它比較兩個 embedding 有多像）。

<details>
<summary>思路</summary>

- **規律**：`result[i][j]` = `a` 的第 i 列和 `b` 的第 j 欄做內積，也就是把 `a[i][k] * b[k][j]` 從 k = 0 加到 m − 1；三層迴圈 i、j、k。結果是 n × p。
- **先檢查維度**：`a` 的欄數要等於 `b` 的列數，不合就 raise `ValueError`，不然會默默算出錯的答案。
- **用內建**：`zip(*b)` 拿到 `b` 的每一欄，再 `sum(x * y for x, y in zip(row, col))`；實務上用 numpy 的 `a @ b`。
- **變化題**：cosine similarity = 兩個向量的內積 ÷ 兩個長度相乘，長度是 `math.sqrt(sum(x * x for x in a))`；方向一樣是 1、垂直是 0、相反是 -1。有一個是零向量時不能除，先問要回傳什麼。
- **最常見的錯**：`b` 的索引寫成 `b[j][k]`，拿到的是 `b` 的第 j 列，算出來是 `a` 乘上 `b` 的轉置，正方形時不會報錯，最難發現。

</details>

<details>
<summary>解法</summary>

**解法：三層迴圈**（O(n × m × p) 時間、O(n × p) 空間）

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

print(matrix_multiply([[1, 2, 3], [4, 5, 6]], [[7, 8], [9, 10], [11, 12]]))
```

<!-- output -->
```text
[[58, 64], [139, 154]]
```
<!-- /output -->

</details>

<details>
<summary>變化題</summary>

**變化題：cosine similarity（不用 numpy）**（O(n) 時間、O(1) 空間）

```python
import math


def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    return dot / (norm_a * norm_b)

print(cosine_similarity([1, 2, 3], [2, 4, 6]), cosine_similarity([1, 0], [0, 1]), cosine_similarity([1, 0], [-1, 0]), round(cosine_similarity([1, 1], [1, 0]), 4))
```

<!-- output -->
```text
1.0 0.0 -1.0 0.7071
```
<!-- /output -->

</details>
