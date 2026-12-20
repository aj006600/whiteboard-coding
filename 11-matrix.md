# 第 11 章 二維陣列和矩陣【常考】

> **一句話重點**：二維陣列就是「list 裡面裝 list」，`matrix[r][c]` 是第 r 列第 c 欄，列數是 `len(matrix)`、欄數是 `len(matrix[0])`。開新的矩陣一定寫 `[[0] * cols for _ in range(rows)]`，不能寫 `[[0] * cols] * rows`。轉置是 `[r][c]` 換成 `[c][r]`；順時針轉 90 度是轉置再左右反轉；螺旋走訪靠四個邊界往內縮；矩陣乘法是三層迴圈。

外層 list 的每一個元素是一列（row），`matrix[r]` 拿到第 r 列，`matrix[r][c]` 再拿那一列的第 c 個。走過每一格就是兩層迴圈，外層走列、內層走欄：

```python
matrix = [[1, 2, 3],
          [4, 5, 6]]
print(len(matrix), len(matrix[0]), matrix[1][2])
for r in range(len(matrix)):
    for c in range(len(matrix[0])):
        print(matrix[r][c], end=" ")
    print()
```

<!-- output -->
```text
2 3 6
1 2 3
4 5 6
```
<!-- /output -->

空矩陣 `[]` 沒有第 0 列，`len(matrix[0])` 會直接出錯，每一題都要先想空矩陣怎麼辦：

<!-- verify: error IndexError -->

```python
matrix = []
print(len(matrix))
print(len(matrix[0]))
```

<!-- output -->
```text
0
IndexError: list index out of range
```
<!-- /output -->

這章每一題開口前幾乎都要問同一組問題：

| 問什麼 | 為什麼 |
|---|---|
| 一定是正方形（n × n）嗎？ | 轉 90 度、原地轉置只適用正方形；m × n 轉置之後形狀會變 |
| 要原地改，還是回傳新的？ | 原地改的慣例是回傳 `None`；回傳新的要自己開好新矩陣 |
| 空矩陣 `[]` 要怎麼處理？ | `len(matrix[0])` 在空矩陣會 `IndexError` |
| 每一列的長度都一樣嗎？ | 長短不一（jagged）的話，欄數不能只看第一列；通常可以假設都一樣 |

| # | 題目 | 優先級 | 一句話 |
|---|---|---|---|
| 11.1 | [轉置矩陣](#111-轉置矩陣常考) | 【常考】 | `result[c][r] = matrix[r][c]`，新矩陣是 cols × rows；用內建是 `zip(*matrix)` |
| 11.2 | [順時針轉 90 度](#112-順時針轉-90-度常考) | 【常考】 | 原地：先轉置，再把每一列左右反轉；兩步順序反過來就變成逆時針 |
| 11.3 | [螺旋走訪](#113-螺旋走訪常考) | 【常考】 | `top`、`bottom`、`left`、`right` 四個邊界，走完一條邊就往內縮；走下面和左邊之前要再檢查一次 |
| 11.4 | [矩陣乘法（不用 numpy）](#114-矩陣乘法不用-numpy常考) | 【常考】 | n × m 乘 m × p 得到 n × p；`result[i][j] += a[i][k] * b[k][j]` 三層迴圈 |

---

## 11.1 轉置矩陣【常考】

<!-- solution: ch11_01_transpose -->

> 練習：[`practice/ch11_01_transpose.py`](practice/ch11_01_transpose.py) · 自我檢查：`python3 scripts/check.py ch11_01`

### 1. 題目

給一個 m × n 的矩陣 `matrix`，回傳它的轉置：原本第 r 列第 c 欄的數字，要放到第 c 列第 r 欄。不一定是正方形。（LeetCode 867）

| 輸入 | 輸出 |
|---|---|
| `[[1, 2, 3], [4, 5, 6]]`（2 × 3） | `[[1, 4], [2, 5], [3, 6]]`（3 × 2） |
| `[[1, 2], [3, 4]]` | `[[1, 3], [2, 4]]` |
| `[]` | `[]` |

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- 不是正方形時，轉置之後形狀會變：2 × 3 變成 3 × 2，新矩陣不能照原本的大小開。
- 回傳的是新的矩陣，原本的不動。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 一定是正方形嗎？ | 正方形才能原地轉置（見追問 1） | 不一定，回傳新的 |
| 可以用 `zip` 嗎？ | 可以的話一行就好 | 兩版都寫 |
| 空矩陣回傳什麼？ | `matrix[0]` 會出錯 | `[]` |

</details>

### 3. 規律與做法

- 原本的第 r 列第 c 欄，放到新的第 c 列第 r 欄：`result[c][r] = matrix[r][c]`。換句話說，原本的每一**欄**變成新的每一**列**。
- 原本是 rows 列、cols 欄，新的是 cols 列、rows 欄。先開好 `[[0] * rows for _ in range(cols)]`，再用兩層迴圈一格一格填。
- 開二維 list 一定要用 list comprehension，每一列才會是各自獨立的 list；`[[0] * rows] * cols` 是**同一個** list 放了好幾次（見錯誤 1）。
- **用內建**：`zip(*matrix)` 把每一列拆開傳給 `zip`，`zip` 每次從每一列各拿一個，第 c 次拿到的剛好是第 c 欄。它給的是 tuple，要轉成 list：

```python
matrix = [[1, 2, 3], [4, 5, 6]]
print(list(zip(*matrix)))
print(list(zip([1, 2, 3], [4, 5, 6])))
```

<!-- output -->
```text
[(1, 4), (2, 5), (3, 6)]
[(1, 4), (2, 5), (3, 6)]
```
<!-- /output -->

`zip(*matrix)` 就等於 `zip([1, 2, 3], [4, 5, 6])`。

### 4. 程式

**用內建：`zip`**

```python
def transpose_zip(matrix):
    return [list(row) for row in zip(*matrix)]
```

**不用內建：先開好新矩陣，再一格一格填**（面試的主解）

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

### 5. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| `zip` | O(m × n) | O(m × n)（新的矩陣） |
| 兩層迴圈 | O(m × n) | O(m × n)（新的矩陣） |

**一句話怎麼講**：「每一格只搬一次，時間 O(m × n)；要回傳一個新的 n × m 矩陣，空間也是 O(m × n)。」

### 6. 常見錯誤

**錯誤 1：用 `[[0] * rows] * cols` 開新矩陣**

<details>
<summary>程式和執行結果</summary>

```python
def transpose_shared_rows(matrix):
    rows, cols = len(matrix), len(matrix[0])
    result = [[0] * rows] * cols
    for r in range(rows):
        for c in range(cols):
            result[c][r] = matrix[r][c]
    return result

print(transpose_shared_rows([[1, 2, 3], [4, 5, 6]]))

grid = [[0] * 3] * 2
grid[0][0] = 9
print(grid)
print(grid[0] is grid[1])
```

<!-- output -->
```text
[[3, 6], [3, 6], [3, 6]]
[[9, 0, 0], [9, 0, 0]]
True
```
<!-- /output -->

`* cols` 複製的是「指向同一個 list 的參照」，三列其實是同一個 list，改其中一列等於每一列一起改，最後每一列都是最後寫進去的 3 和 6。`[[0] * 3] * 2` 也一樣：只改了 `grid[0][0]`，兩列都變成 9。外層要用 `for _ in range(...)` 每次建一個新的 list。

</details>

**錯誤 2：新矩陣的大小開反了**

<details>
<summary>程式和執行結果</summary>

<!-- verify: error IndexError -->

```python
def transpose_wrong_shape(matrix):
    rows, cols = len(matrix), len(matrix[0])
    result = [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            result[c][r] = matrix[r][c]
    return result

print(transpose_wrong_shape([[1, 2], [3, 4]]))
print(transpose_wrong_shape([[1, 2, 3], [4, 5, 6]]))
```

<!-- output -->
```text
[[1, 3], [2, 4]]
IndexError: list index out of range
```
<!-- /output -->

照原本的 rows × cols 開，正方形剛好看不出來；2 × 3 的時候新矩陣只有 2 列，寫到 `result[2]` 就出錯。測試一定要拿不是正方形的矩陣。

</details>

**錯誤 3：`zip` 給的 tuple 沒轉成 list**

<details>
<summary>程式和執行結果</summary>

```python
def transpose_tuples(matrix):
    return list(zip(*matrix))

print(transpose_tuples([[1, 2, 3], [4, 5, 6]]))
print(transpose_tuples([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]])
```

<!-- output -->
```text
[(1, 4), (2, 5), (3, 6)]
False
```
<!-- /output -->

每一列是 tuple（小括號），和題目要的 list of list 比較是 `False`。

</details>

### 7. 追問與變化題

**追問 1：正方形可以原地轉置嗎？**

<details>
<summary>答案</summary>

可以，沿著左上到右下的對角線，把 `matrix[r][c]` 和 `matrix[c][r]` 對調。只換對角線右上那一半（`c` 從 `r + 1` 開始），每一對只換一次：

```python
def transpose_in_place(matrix):
    n = len(matrix)
    for r in range(n):
        for c in range(r + 1, n):
            matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]

m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
transpose_in_place(m)
for row in m:
    print(row)
```

<!-- output -->
```text
[1, 4, 7]
[2, 5, 8]
[3, 6, 9]
```
<!-- /output -->

`c` 從 0 開始的話，每一對會被換兩次，等於沒換（見 [11.2 錯誤 1](#112-順時針轉-90-度常考)）。不是正方形就不能原地轉置，因為形狀會變。

</details>

**追問 2：兩條對角線的和？**（LeetCode 1572）

<details>
<summary>答案</summary>

主對角線是 `r == c`，另一條是 `r + c == n - 1`。n 是奇數時，正中間那一格兩條都算到了，要扣掉一次：

```python
def diagonal_sum(matrix):
    n = len(matrix)
    total = 0
    for i in range(n):
        total += matrix[i][i] + matrix[i][n - 1 - i]
    if n % 2 == 1:
        total -= matrix[n // 2][n // 2]
    return total

print(diagonal_sum([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
print(diagonal_sum([[1, 2], [3, 4]]))
```

<!-- output -->
```text
25
10
```
<!-- /output -->

第一個是 1 + 5 + 9 加上 3 + 5 + 7，中間的 5 算了兩次，扣一次得 25。只走 n 次，時間 O(n)。

</details>

---

## 11.2 順時針轉 90 度【常考】

<!-- solution: ch11_02_rotate_matrix -->

> 練習：[`practice/ch11_02_rotate_matrix.py`](practice/ch11_02_rotate_matrix.py) · 自我檢查：`python3 scripts/check.py ch11_02`

### 1. 題目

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

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- 原地修改、不回傳：函式結束後，呼叫的人手上那個 `matrix` 就要是轉好的。
- 順時針：原本的第一列 `1 2 3`，轉完變成最右邊那一欄（由上往下 1、2、3）。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 可以開一個新的矩陣嗎？ | 原地的話只能用 O(1) 的額外空間 | 先寫新矩陣的版本，再改成原地 |
| 一定是正方形嗎？ | 不是正方形，轉完形狀會變，不可能原地 | 是 |
| 順時針還是逆時針？ | 兩種的步驟順序不同 | 順時針 |

</details>

### 3. 規律與做法

- 看位置：原本的 `(r, c)` 轉完會到 `(c, n - 1 - r)`。第 0 列跑到最後一欄、第 1 列跑到倒數第二欄，以此類推。
- **最直覺**：開一個新矩陣，照這個公式一格一格搬：`result[c][n - 1 - r] = matrix[r][c]`。
- **原地**：順時針 90 度 = 先**轉置**（沿左上到右下的對角線翻），再把**每一列左右反轉**。用 3 × 3 實際跑一次：

```python
m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
for r in range(3):
    for c in range(r + 1, 3):
        m[r][c], m[c][r] = m[c][r], m[r][c]
print("轉置後：", m)
for row in m:
    row.reverse()
print("每列反轉：", m)
```

<!-- output -->
```text
轉置後： [[1, 4, 7], [2, 5, 8], [3, 6, 9]]
每列反轉： [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
```
<!-- /output -->

### 4. 程式

**最直覺：開一個新矩陣**

```python
def rotate_copy(matrix):
    n = len(matrix)
    result = [[0] * n for _ in range(n)]
    for r in range(n):
        for c in range(n):
            result[c][n - 1 - r] = matrix[r][c]
    return result
```

**解法：原地，先轉置再左右反轉**（面試的主解）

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

`rotate_copy` 回傳新的矩陣，`m` 本身沒變；`rotate` 回傳 `None`，轉好的結果直接在 `m` 裡。

### 5. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 開新矩陣 | O(n²) | O(n²) |
| 原地：轉置 + 反轉 | O(n²) | O(1) |

**一句話怎麼講**：「每一格只動常數次，時間 O(n²)；轉置和反轉都是兩兩交換，不用新的矩陣，額外空間 O(1)。」

### 6. 常見錯誤

**錯誤 1：轉置時 `c` 從 0 開始**

<details>
<summary>程式和執行結果</summary>

```python
def rotate_swap_twice(matrix):
    n = len(matrix)
    for r in range(n):
        for c in range(n):
            matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
    for row in matrix:
        row.reverse()

m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
rotate_swap_twice(m)
print(m)
```

<!-- output -->
```text
[[3, 2, 1], [6, 5, 4], [9, 8, 7]]
```
<!-- /output -->

走到 `(0, 1)` 時和 `(1, 0)` 換了一次，走到 `(1, 0)` 又換回來，整個轉置等於沒做，只剩下左右反轉，變成左右鏡像。

</details>

**錯誤 2：先反轉再轉置**

<details>
<summary>程式和執行結果</summary>

```python
def rotate_wrong_order(matrix):
    n = len(matrix)
    for row in matrix:
        row.reverse()
    for r in range(n):
        for c in range(r + 1, n):
            matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]

m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
rotate_wrong_order(m)
print(m)
```

<!-- output -->
```text
[[3, 6, 9], [2, 5, 8], [1, 4, 7]]
```
<!-- /output -->

兩步的順序反了，轉出來是**逆時針** 90 度（第一列變成 3、6、9）。不確定的話，拿 2 × 2 在紙上走一次最快。

</details>

**錯誤 3：在函式裡寫 `matrix = ...`**

<details>
<summary>程式和執行結果</summary>

```python
def rotate_rebind(matrix):
    matrix = rotate_copy(matrix)

def rotate_slice_assign(matrix):
    matrix[:] = rotate_copy(matrix)

m = [[1, 2], [3, 4]]
rotate_rebind(m)
print(m)
rotate_slice_assign(m)
print(m)
```

<!-- output -->
```text
[[1, 2], [3, 4]]
[[3, 1], [4, 2]]
```
<!-- /output -->

`matrix = ...` 只是讓函式裡的名字改指向新的 list，外面的 `m` 還是原本那個，所以沒變。`matrix[:] = ...` 才是把原本那個 list 的內容換掉；不過這樣還是先開了一個 n × n 的新矩陣，空間 O(n²)，不算真正的原地。

</details>

### 7. 追問與變化題

**追問 1：逆時針轉 90 度？**

<details>
<summary>答案</summary>

先轉置，再把**列的順序**上下反轉（`matrix.reverse()`）；或是先把每一列左右反轉再轉置（就是錯誤 2 的寫法）。

```python
def rotate_counterclockwise(matrix):
    n = len(matrix)
    for r in range(n):
        for c in range(r + 1, n):
            matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
    matrix.reverse()

m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
rotate_counterclockwise(m)
for row in m:
    print(row)
```

<!-- output -->
```text
[3, 6, 9]
[2, 5, 8]
[1, 4, 7]
```
<!-- /output -->

</details>

**追問 2：不是正方形，或可以用內建？**

<details>
<summary>答案</summary>

一行：先把列的順序上下顛倒（`matrix[::-1]`），再用 `zip` 轉置。回傳的是新的矩陣，所以不是正方形也可以：

```python
def rotate_zip(matrix):
    return [list(row) for row in zip(*matrix[::-1])]

print(rotate_zip([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
print(rotate_zip([[1, 2, 3], [4, 5, 6]]))
```

<!-- output -->
```text
[[7, 4, 1], [8, 5, 2], [9, 6, 3]]
[[4, 1], [5, 2], [6, 3]]
```
<!-- /output -->

2 × 3 轉完是 3 × 2。

</details>

---

## 11.3 螺旋走訪【常考】

<!-- solution: ch11_03_spiral_order -->

> 練習：[`practice/ch11_03_spiral_order.py`](practice/ch11_03_spiral_order.py) · 自我檢查：`python3 scripts/check.py ch11_03`

### 1. 題目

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

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- 不一定是正方形；只有一列、只有一欄、轉到最後中間只剩一列，都要對。
- 每個元素剛好出現一次，答案的長度一定是 m × n，可以拿來檢查。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 一定是正方形嗎？ | 不是正方形時，最後剩下的可能是一列或一欄，最容易重複算 | 不一定 |
| 空矩陣回傳什麼？ | `matrix[0]` 會出錯 | `[]` |
| 可以改原本的矩陣嗎？ | 「走過就做記號」的寫法會想直接改格子裡的值 | 不行，另外記 |

</details>

### 3. 規律與做法

- **最直覺**：模擬走路。照目前的方向（右、下、左、上）走，下一格超出範圍或已經走過，就右轉。要另外開一個 `seen` 記哪些格子走過了。
- **四個邊界**：用四個變數記「還沒走的範圍」。`top`、`bottom` 是還沒走的第一列和最後一列，`left`、`right` 是還沒走的第一欄和最後一欄。
- 一圈分四段，每走完一段就把那條邊往內縮：
  1. 上面一列，由左到右，走完 `top += 1`。
  2. 右邊一欄，由上到下，走完 `right -= 1`。
  3. 下面一列，由右到左，走完 `bottom -= 1`。
  4. 左邊一欄，由下到上，走完 `left += 1`。
- 走完上面和右邊之後範圍已經縮了，可能已經沒有「下面那一列」或「左邊那一欄」（只剩一列或一欄的時候）。所以走下面之前要再檢查 `top <= bottom`，走左邊之前要再檢查 `left <= right`；漏掉這兩個檢查，就會重複算（見錯誤 1）。

### 4. 程式

**最直覺：撞到邊界或走過的格子就右轉**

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

`dr`、`dc` 是四個方向（右、下、左、上）每走一步列和欄的變化，`d = (d + 1) % 4` 就是右轉。總共走 `rows * cols` 步，剛好每格一次。

**解法：四個邊界往內縮**（面試的主解）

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

倒著走的 `range` 終點要多減 1：`range(right, left - 1, -1)` 才會走到 `left`。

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

### 5. 複雜度

| 寫法 | 時間 | 空間（不算答案本身） |
|---|---|---|
| 撞牆就右轉 | O(m × n) | O(m × n)（`seen`） |
| 四個邊界 | O(m × n) | O(1) |

**一句話怎麼講**：「每一格剛好拿一次，時間 O(m × n)；四個邊界的寫法只用四個變數，不用記哪些走過，額外空間 O(1)。」

### 6. 常見錯誤

**錯誤 1：走下面和左邊之前沒有再檢查**

<details>
<summary>程式和執行結果</summary>

```python
def spiral_no_recheck(matrix):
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
        for c in range(right, left - 1, -1):
            result.append(matrix[bottom][c])
        bottom -= 1
        for r in range(bottom, top - 1, -1):
            result.append(matrix[r][left])
        left += 1
    return result

print(spiral_no_recheck([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
print(spiral_no_recheck([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]))
print(spiral_no_recheck([[1, 2, 3]]))
print(spiral_no_recheck([[1], [2], [3]]))
```

<!-- output -->
```text
[1, 2, 3, 6, 9, 8, 7, 4, 5]
[1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7, 6]
[1, 2, 3, 2, 1]
[1, 2, 3, 2]
```
<!-- /output -->

3 × 3 剛好是對的，只拿正方形測會以為沒問題。3 × 4 轉到第二圈時只剩中間一列 `6 7`，走完上面那一列之後已經沒有「下面那一列」了，卻又倒著走回去，6 多算一次。只有一列時更明顯：走完 1、2、3 又倒著走回 2、1；只有一欄時多了一個 2。

</details>

**錯誤 2：倒著走的 `range` 終點沒有減 1**

<details>
<summary>程式和執行結果</summary>

```python
def spiral_range_end(matrix):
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
            for r in range(bottom, top, -1):
                result.append(matrix[r][left])
            left += 1
    return result

print(spiral_range_end([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
```

<!-- output -->
```text
[1, 2, 3, 6, 9, 8, 7, 5]
```
<!-- /output -->

往上走左邊那一欄時寫成 `range(bottom, top, -1)`，`range` 不包含終點，`top` 那一列的 4 沒拿到，答案少一個。往回走的 `range` 終點要寫 `top - 1`、`left - 1`。

</details>

### 7. 追問與變化題

**追問 1：反過來，把 1 到 n² 照螺旋的順序填進 n × n 的矩陣？**（LeetCode 59）

<details>
<summary>答案</summary>

一樣是四個邊界，只是把「讀出來」改成「寫進去」：

```python
def spiral_matrix(n):
    result = [[0] * n for _ in range(n)]
    top, bottom, left, right = 0, n - 1, 0, n - 1
    num = 1
    while top <= bottom and left <= right:
        for c in range(left, right + 1):
            result[top][c] = num
            num += 1
        top += 1
        for r in range(top, bottom + 1):
            result[r][right] = num
            num += 1
        right -= 1
        if top <= bottom:
            for c in range(right, left - 1, -1):
                result[bottom][c] = num
                num += 1
            bottom -= 1
        if left <= right:
            for r in range(bottom, top - 1, -1):
                result[r][left] = num
                num += 1
            left += 1
    return result

for row in spiral_matrix(4):
    print(row)
```

<!-- output -->
```text
[1, 2, 3, 4]
[12, 13, 14, 5]
[11, 16, 15, 6]
[10, 9, 8, 7]
```
<!-- /output -->

</details>

**追問 2：有沒有更短的寫法？**

<details>
<summary>答案</summary>

每次拿掉最上面那一列，再把剩下的矩陣**逆時針**轉 90 度，下一段要走的就又跑到最上面：

```python
def spiral_order_pop(matrix):
    matrix = [row[:] for row in matrix]
    result = []
    while matrix:
        result += matrix.pop(0)
        matrix = [list(row) for row in zip(*matrix)][::-1]
    return result

print(spiral_order_pop([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]))
```

<!-- output -->
```text
[1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
```
<!-- /output -->

第一行先複製一份，才不會改到呼叫的人手上的矩陣。好記，但每拿一列就把剩下的整個矩陣重建一次，總時間比 O(m × n) 多；面試時先寫四個邊界的版本，這個當加分講。

</details>

---

## 11.4 矩陣乘法（不用 numpy）【常考】

<!-- solution: ch11_04_matrix_multiply -->

> 練習：[`practice/ch11_04_matrix_multiply.py`](practice/ch11_04_matrix_multiply.py) · 自我檢查：`python3 scripts/check.py ch11_04`

### 1. 題目

給兩個矩陣 `a`（n × m）和 `b`（m × p），不用 numpy，回傳乘積 `a × b`（n × p）。`a` 的欄數不等於 `b` 的列數（或有一個是空的）時，raise `ValueError`。

| 輸入 | 輸出 |
|---|---|
| `a = [[1, 2, 3], [4, 5, 6]]`（2 × 3），`b = [[7, 8], [9, 10], [11, 12]]`（3 × 2） | `[[58, 64], [139, 154]]`（2 × 2） |
| `a = [[1, 2], [3, 4]]`，`b = [[1, 0], [0, 1]]`（單位矩陣） | `[[1, 2], [3, 4]]` |
| `a` 是 2 × 3，`b` 是 2 × 2 | `ValueError` |

結果的第 i 列第 j 欄，是 `a` 的第 i 列和 `b` 的第 j 欄**對應位置相乘再加起來**（內積）。例如左上角的 58 = 1 × 7 + 2 × 9 + 3 × 11。

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- 結果的大小是 n × p（`a` 的列數 × `b` 的欄數），不是 n × m。
- 順序有差：`a × b` 和 `b × a` 通常不一樣，大小可能也不同，甚至可能根本不能乘。
- 不是「對應位置相乘」（那是 element-wise，numpy 的 `*`）；矩陣乘法是列和欄做內積（numpy 的 `@`）。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 維度不合怎麼辦？ | 不檢查的話，可能算出一個看起來正常的錯答案（見錯誤 3） | raise `ValueError` |
| 可以用 numpy 嗎？ | 實務上一定用 numpy；面試是要看你懂不懂定義 | 不行，只用 list |
| 空矩陣呢？ | `a[0]` 會出錯 | 當成維度不合 |

</details>

### 3. 規律與做法

- 公式：`result[i][j]` = 把 `a[i][k] * b[k][j]` 從 k = 0 加到 k = m − 1。
- 三層迴圈：`i` 走 `a` 的每一列、`j` 走 `b` 的每一欄、`k` 走中間那個共同的長度 m。
- 先檢查 `len(a[0]) == len(b)`，再開好 n × p 的結果矩陣（一樣要用 list comprehension，見 [11.1 錯誤 1](#111-轉置矩陣常考)）。
- **用內建的寫法**：`zip(*b)` 拿到 `b` 的每一欄（就是 11.1 的轉置），`a` 的每一列和 `b` 的每一欄做內積 `sum(x * y for x, y in zip(row, col))`。
- 這是 AI 工作最核心的運算：神經網路每一層的計算、比對 embedding 的相似度，底下都是矩陣乘法。面試時能先寫出定義，再說實務上用 numpy 的 `a @ b`，是最好的回答。

### 4. 程式

**解法一：三層迴圈**（面試的主解）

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

**解法二：`zip` 拿到 `b` 的每一欄，再做內積**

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

`a × b` 是 2 × 2，`b × a` 卻是 3 × 3，順序不能換。維度不合時：

<!-- verify: error ValueError -->

```python
print(matrix_multiply([[1, 2, 3], [4, 5, 6]], [[1, 0], [0, 1]]))
```

<!-- output -->
```text
ValueError: a 的欄數要等於 b 的列數
```
<!-- /output -->

### 5. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 三層迴圈 | O(n × m × p) | O(n × p)（結果） |
| `zip` + 內積 | O(n × m × p) | O(n × p) + O(m × p)（`b` 轉置的那一份） |

兩個 n × n 的矩陣相乘就是 O(n³)。

**一句話怎麼講**：「結果有 n × p 格，每一格要做 m 次乘法和加法，所以時間是 O(n·m·p)，兩個 n × n 就是 O(n³)；空間是結果本身的 O(n·p)。」

### 6. 常見錯誤

**錯誤 1：結果矩陣的大小開錯**

<details>
<summary>程式和執行結果</summary>

<!-- verify: error IndexError -->

```python
def multiply_wrong_size(a, b):
    n, m, p = len(a), len(b), len(b[0])
    result = [[0] * m for _ in range(n)]
    for i in range(n):
        for j in range(p):
            for k in range(m):
                result[i][j] += a[i][k] * b[k][j]
    return result

print(multiply_wrong_size([[1, 2, 3], [4, 5, 6]], [[7, 8], [9, 10], [11, 12]]))
print(multiply_wrong_size([[1, 2], [3, 4]], [[1, 2, 3], [4, 5, 6]]))
```

<!-- output -->
```text
[[58, 64, 0], [139, 154, 0]]
IndexError: list index out of range
```
<!-- /output -->

第一個結果應該是 2 × 2，卻開成 2 × 3，多出來的那一欄永遠是 0。第二個反過來，結果應該是 2 × 3（p 比 m 大），卻只開了 2 × 2，寫到第三欄就出錯。

</details>

**錯誤 2：`b` 的索引寫反**

<details>
<summary>程式和執行結果</summary>

```python
def multiply_wrong_index(a, b):
    n, m, p = len(a), len(b), len(b[0])
    result = [[0] * p for _ in range(n)]
    for i in range(n):
        for j in range(p):
            for k in range(m):
                result[i][j] += a[i][k] * b[j][k]
    return result

print(multiply_wrong_index([[1, 2], [3, 4]], [[5, 6], [7, 8]]))
print(matrix_multiply([[1, 2], [3, 4]], [[5, 6], [7, 8]]))
```

<!-- output -->
```text
[[17, 23], [39, 53]]
[[19, 22], [43, 50]]
```
<!-- /output -->

`b[j][k]` 拿的是 `b` 的第 j **列**，不是第 j 欄，算出來的其實是 `a` 乘上 `b` 的轉置。正方形的時候不會出錯，只是答案不對，最難發現。拿單位矩陣測也看不出來（單位矩陣轉置還是自己），要手算一格對一下：左上角應該是 1 × 5 + 2 × 7 = 19，不是 17。

</details>

**錯誤 3：沒檢查維度**

<details>
<summary>程式和執行結果</summary>

```python
def multiply_no_check(a, b):
    n, m, p = len(a), len(b), len(b[0])
    result = [[0] * p for _ in range(n)]
    for i in range(n):
        for j in range(p):
            for k in range(m):
                result[i][j] += a[i][k] * b[k][j]
    return result

print(multiply_no_check([[1, 2, 3], [4, 5, 6]], [[1, 0], [0, 1]]))
```

<!-- output -->
```text
[[1, 2], [4, 5]]
```
<!-- /output -->

`a` 是 2 × 3、`b` 是 2 × 2，根本不能乘；但 `m` 拿的是 `len(b)`，`a` 的第三欄被默默忽略，算出一個看起來很正常的答案。所以一開始就要檢查，不合就 raise。

</details>

### 7. 追問與變化題

**追問 1：兩個向量的 cosine similarity？**（比對 embedding 常用）

<details>
<summary>答案</summary>

內積除以兩個向量長度的乘積。方向一樣是 1、垂直是 0、相反是 -1。零向量沒有方向，要先問怎麼處理，這裡回傳 0.0，避免除以 0：

```python
import math

def cosine_similarity(u, v):
    dot = sum(x * y for x, y in zip(u, v))
    norm_u = math.sqrt(sum(x * x for x in u))
    norm_v = math.sqrt(sum(y * y for y in v))
    if norm_u == 0 or norm_v == 0:
        return 0.0
    return dot / (norm_u * norm_v)

print(round(cosine_similarity([1, 2, 3], [2, 4, 6]), 4))
print(round(cosine_similarity([1, 0], [0, 1]), 4))
print(round(cosine_similarity([1, 0], [-1, 0]), 4))
print(cosine_similarity([0, 0], [1, 2]))
```

<!-- output -->
```text
1.0
0.0
-1.0
0.0
```
<!-- /output -->

`[2, 4, 6]` 是 `[1, 2, 3]` 的兩倍，方向一樣，所以是 1。一次拿一個問題向量去比很多篇文件的向量，就是把文件向量排成一個矩陣，做一次矩陣乘法。

</details>

**追問 2：實務上為什麼用 numpy，它為什麼比較快？**

<details>
<summary>答案</summary>

- 三層 Python 迴圈，每一次乘法和加法都要經過直譯器，處理的是一個一個 Python 的 `int` / `float` 物件。
- numpy 的陣列是一整塊連續、同型別的記憶體，迴圈在編譯好的 C 程式裡跑；矩陣乘法（`a @ b`）還會交給 BLAS 這類高度最佳化的函式庫，用上 SIMD 指令、對快取友善的分塊計算和多執行緒。
- 複雜度一樣是 O(n³)，差在每一步的成本，所以快很多倍。GPU 則是再把大量的乘加同時做。
- 面試時：「先寫三層迴圈證明懂定義，再說實務上用 numpy 的 `a @ b`。」

</details>
