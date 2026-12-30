# 第 1 章 印圖形【必考】

| # | 題目 | 優先級 |
|---|---|---|
| 1.1 | [直角三角形](#11-直角三角形必考) | 【必考】 |
| 1.2 | [置中金字塔](#12-置中金字塔必考) | 【必考】 |
| 1.3 | [空心直角三角形](#13-空心直角三角形必考) | 【必考】 |
| 1.4 | [數字三角形](#14-數字三角形必考) | 【必考】 |
| 1.5 | [九九乘法表](#15-九九乘法表必考) | 【必考】 |
| 1.6 | [巴斯卡三角形](#16-巴斯卡三角形常考) | 【常考】 |

---

## 1.1 直角三角形【必考】

<!-- solution: ch01_01_right_triangle -->

> 練習：[`practice/ch01_01_right_triangle.py`](practice/ch01_01_right_triangle.py) · 自我檢查：`python3 scripts/check.py ch01_01`

### 題目

印出 n 行的直角三角形：第 i 行印 i 個星號。n = 4 時要印出：

<!-- gen: printed(right_triangle_mul(4)) -->

```text
*
**
***
****
```

<!-- /gen -->

變化題：倒過來的、靠右對齊的版本。

<details>
<summary>思路</summary>

- **規律**：第 i 行印 i 個星號，`print("*" * i)`；外層 `for i in range(1, n + 1)` 跑 n 行，i 就是「第幾行」。
- **變化題**：倒的是 n − i + 1 個星號；靠右是 n − i 個空格 + i 個星號，行尾不補空格。
- **不准用字串乘法時**：改成巢狀迴圈，內層 `print("*", end="")` 不換行，一行印完再 `print()` 換行。
- **最常見的錯**：外層寫 `range(n)`，i 從 0 開始，第一行變成空行、最後一行少一顆。

</details>

<details>
<summary>解法</summary>

**解法：字串乘法**（O(n²) 時間、O(n) 空間）

```python
def right_triangle_mul(n):
    for i in range(1, n + 1):
        print("*" * i)

right_triangle_mul(4)
```

<!-- output -->
```text
*
**
***
****
```
<!-- /output -->

</details>

<details>
<summary>變化題</summary>

**變化題 1：倒直角三角形**（O(n²) 時間、O(n) 空間）

```python
def inverted_triangle_mul(n):
    for i in range(1, n + 1):
        print("*" * (n - i + 1))

inverted_triangle_mul(4)
```

<!-- output -->
```text
****
***
**
*
```
<!-- /output -->

**變化題 2：靠右對齊的直角三角形**（O(n²) 時間、O(n) 空間）

```python
def right_aligned_mul(n):
    for i in range(1, n + 1):
        print(" " * (n - i) + "*" * i)

right_aligned_mul(4)
```

<!-- output -->
```text
   *
  **
 ***
****
```
<!-- /output -->

</details>

---

## 1.2 置中金字塔【必考】

<!-- solution: ch01_02_pyramid -->

> 練習：[`practice/ch01_02_pyramid.py`](practice/ch01_02_pyramid.py) · 自我檢查：`python3 scripts/check.py ch01_02`

### 題目

印出 n 行的置中金字塔。n = 4 時要印出：

<!-- gen: printed(pyramid_mul(4)) -->

```text
   *
  ***
 *****
*******
```

<!-- /gen -->

變化題：倒金字塔、菱形（金字塔接上少一行的倒金字塔）。

<details>
<summary>思路</summary>

- **推法**：用 · 畫出 n = 4 的圖，列「第 i 行、空格數、星號數」的表，每一欄的公式都是：第 1 行的值 + (i − 1) × 每行變化。
- **規律**：第 i 行 = n − i 個空格 + 2i − 1 個星號。星號是奇數，左右各多一顆才對稱。
- **變化題**：倒金字塔是 i − 1 個空格 + 2(n − i) + 1 個星號；菱形是金字塔再接 i 從 n − 1 倒數到 1 的同一個公式，中間那行只印一次。
- **最常見的錯**：`print(" " * a, "*" * b)` 用逗號隔開，中間會多印一個空格，每行都往右偏一格；要用 `+` 接起來。

</details>

<details>
<summary>解法</summary>

**解法：字串乘法**（O(n²) 時間、O(n) 空間）

```python
def pyramid_mul(n):
    for i in range(1, n + 1):
        print(" " * (n - i) + "*" * (2 * i - 1))

pyramid_mul(4)
```

<!-- output -->
```text
   *
  ***
 *****
*******
```
<!-- /output -->

</details>

<details>
<summary>變化題</summary>

**變化題：倒金字塔**（O(n²) 時間、O(n) 空間）

```python
def inverted_pyramid_mul(n):
    for i in range(1, n + 1):
        print(" " * (i - 1) + "*" * (2 * (n - i) + 1))

inverted_pyramid_mul(4)
```

<!-- output -->
```text
*******
 *****
  ***
   *
```
<!-- /output -->

**變化題：菱形**（O(n²) 時間、O(n) 空間）

```python
def diamond_mul(n):
    for i in range(1, n + 1):
        print(" " * (n - i) + "*" * (2 * i - 1))
    for i in range(n - 1, 0, -1):
        print(" " * (n - i) + "*" * (2 * i - 1))

diamond_mul(4)
```

<!-- output -->
```text
   *
  ***
 *****
*******
 *****
  ***
   *
```
<!-- /output -->

</details>

---

## 1.3 空心直角三角形【必考】

<!-- solution: ch01_03_hollow_triangle -->

> 練習：[`practice/ch01_03_hollow_triangle.py`](practice/ch01_03_hollow_triangle.py) · 自我檢查：`python3 scripts/check.py ch01_03`

### 題目

印出 n 行的空心直角三角形：只印出三條邊，裡面是空格。n = 5 時要印出：

<!-- gen: printed(hollow_triangle_mul(5)) -->

```text
*
**
* *
*  *
*****
```

<!-- /gen -->

變化題：正方形與空心正方形。

<details>
<summary>思路</summary>

- **規律**：第 1 行一顆、第 n 行 n 顆；中間的行頭尾各一顆，中間 i − 2 個空格。
- **另一種想法**：一格一格判斷在不在邊上（`j == 1` 左邊、`j == i` 斜邊、`i == n` 底邊），在邊上印星號，不然印空格；空心正方形、X 形都能用這招。
- **變化題**：空心正方形是第 1 行和第 n 行全滿，中間的行頭尾各一顆、中間 n − 2 個空格。
- **最常見的錯**：第 1 行沒有特別處理。`" " * (1 - 2)` 不會報錯，而是空字串，第一行就變成兩顆星。

</details>

<details>
<summary>解法</summary>

**解法：字串乘法，一行一行分類**（O(n²) 時間、O(n) 空間）

```python
def hollow_triangle_mul(n):
    for i in range(1, n + 1):
        if i == 1:
            print("*")
        elif i == n:
            print("*" * n)
        else:
            print("*" + " " * (i - 2) + "*")

hollow_triangle_mul(5)
```

<!-- output -->
```text
*
**
* *
*  *
*****
```
<!-- /output -->

</details>

<details>
<summary>變化題</summary>

**變化題：正方形與空心正方形**（O(n²) 時間、O(n) 空間）

```python
def square_mul(n):
    for i in range(1, n + 1):
        print("*" * n)

def hollow_square_mul(n):
    for i in range(1, n + 1):
        if i == 1 or i == n:
            print("*" * n)
        else:
            print("*" + " " * (n - 2) + "*")

square_mul(4)
print("---")
hollow_square_mul(4)
print("---")
hollow_square_mul(2)
```

<!-- output -->
```text
****
****
****
****
---
****
*  *
*  *
****
---
**
**
```
<!-- /output -->

</details>

---

## 1.4 數字三角形【必考】

<!-- solution: ch01_04_number_triangle -->

> 練習：[`practice/ch01_04_number_triangle.py`](practice/ch01_04_number_triangle.py) · 自我檢查：`python3 scripts/check.py ch01_04`

### 題目

印出 n 行：第 i 行印出 1 到 i 的數字，中間不空格。n = 4 時要印出：

<!-- gen: printed(number_triangle_accumulate(4)) -->

```text
1
12
123
1234
```

<!-- /gen -->

<details>
<summary>思路</summary>

- **規律**：第 i 行就是上一行再接上 i：用字串 `row` 記住上一行，每一行 `row += str(i)` 再印。
- **最常見的錯**：`row += i` 沒轉成字串會 `TypeError`；印成 `str(i) * i` 會變成 `1`、`22`、`333`，那是另一種圖形。

</details>

<details>
<summary>解法</summary>

**解法：一層迴圈，每行接上一個數字**（O(n²) 時間、O(n) 空間）

```python
def number_triangle_accumulate(n):
    row = ""
    for i in range(1, n + 1):
        row += str(i)
        print(row)

number_triangle_accumulate(4)
```

<!-- output -->
```text
1
12
123
1234
```
<!-- /output -->

</details>

---

## 1.5 九九乘法表【必考】

<!-- solution: ch01_05_multiplication_table -->

> 練習：[`practice/ch01_05_multiplication_table.py`](practice/ch01_05_multiplication_table.py) · 自我檢查：`python3 scripts/check.py ch01_05`

### 題目

印出下三角形的乘法表：第 i 行印出 1×i 到 i×i，項目之間用一個空格隔開，行尾不要有空格。n 預設是 9。n = 4 時要印出：

<!-- gen: printed(multiplication_table_join(4)) -->

```text
1x1=1
1x2=2 2x2=4
1x3=3 2x3=6 3x3=9
1x4=4 2x4=8 3x4=12 4x4=16
```

<!-- /gen -->

<details>
<summary>思路</summary>

- **規律**：外層 i 是第幾行，內層 j 從 1 跑到 i，每一項是 `f"{j}x{i}={j * i}"`。
- **空格**：把一行的項目放進 list，`" ".join(row)` 只在項目之間放空格，不用判斷是不是最後一項。
- **最常見的錯**：用 `print(..., end=" ")` 每一項後面都印空格，行尾會多一個空格，肉眼看不出來，逐字比對的測試會錯；內層寫成 `range(1, i)` 會少最後一項。

</details>

<details>
<summary>解法</summary>

**解法：每行先組成 list，再 `join`**（O(n²) 時間、O(n) 空間）

```python
def multiplication_table_join(n=9):
    for i in range(1, n + 1):
        row = []
        for j in range(1, i + 1):
            row.append(f"{j}x{i}={j * i}")
        print(" ".join(row))

multiplication_table_join(4)
```

<!-- output -->
```text
1x1=1
1x2=2 2x2=4
1x3=3 2x3=6 3x3=9
1x4=4 2x4=8 3x4=12 4x4=16
```
<!-- /output -->

</details>

---

## 1.6 巴斯卡三角形【常考】

<!-- solution: ch01_06_pascal_triangle -->

> 練習：[`practice/ch01_06_pascal_triangle.py`](practice/ch01_06_pascal_triangle.py) · 自我檢查：`python3 scripts/check.py ch01_06`

### 題目

`pascal_rows(n)` 回傳巴斯卡三角形的前 n 行（每行一個 list）：每行頭尾是 1，中間每個數字是上一行「左上 + 右上」。`print_pascal(n)` 把它印成置中的三角形，數字之間空一格。

```python
print(pascal_rows(5))
```

<!-- output -->
```text
[[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
```
<!-- /output -->

<!-- gen: printed(print_pascal(5)) -->

```text
    1
   1 1
  1 2 1
 1 3 3 1
1 4 6 4 1
```

<!-- /gen -->

<details>
<summary>思路</summary>

- **規律**：每一行頭尾是 1，中間 `row[j] = 上一行[j - 1] + 上一行[j]`，j 從 1 跑到 i − 1。
- **用內建**：第 i 行第 j 個就是組合數 `math.comb(i, j)`。
- **印出來**：第 i 行（從 1 算）寬 2i − 1，跟金字塔一樣前面印 n − i 個空格。
- **最常見的錯**：每一行重複用同一個 list，`rows` 裡全部會變成最後一行的樣子；每一行都要建新的 list。

</details>

<details>
<summary>解法</summary>

**解法：由上一行推出下一行**（O(n²) 時間、O(n²) 空間）

```python
def pascal_rows(n):
    rows = []
    for i in range(n):
        row = [1] * (i + 1)
        for j in range(1, i):
            row[j] = rows[i - 1][j - 1] + rows[i - 1][j]
        rows.append(row)
    return rows

print(pascal_rows(5))
```

<!-- output -->
```text
[[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
```
<!-- /output -->

**印出置中的三角形**（O(n²) 時間、O(n²) 空間）

```python
def print_pascal(n):
    rows = pascal_rows(n)
    for i in range(1, n + 1):
        print(" " * (n - i) + " ".join(str(x) for x in rows[i - 1]))

print_pascal(4)
```

<!-- output -->
```text
   1
  1 1
 1 2 1
1 3 3 1
```
<!-- /output -->

</details>
