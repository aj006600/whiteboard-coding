# 第 2 章 印圖形【必考】

> **一句話重點**：不要盯著圖想程式。先用 · 把空格畫出來，列一張「第 i 行、前面空格、符號數」的表，從表推出公式，最後才寫程式：外層迴圈跑每一行，每一行印「空格數」個空格加「符號數」個符號。

這場面試考過「印出三角形」。這類題目真正在考的是：**能不能把「第 i 行要印幾個空格、幾個符號」推得出來、講得清楚**。程式本身都很短，卡住的人幾乎都是跳過了推導、直接寫迴圈，然後在差一的地方來回改。

| # | 題目 | 優先級 | 第 i 行（n 行） |
|---|---|---|---|
| 2.1 | [直角三角形](#21-直角三角形必考) | 【必考】 | 0 個空格、i 個星號 |
| 2.2 | [倒直角三角形](#22-倒直角三角形必考) | 【必考】 | 0 個空格、n - i + 1 個星號 |
| 2.3 | [靠右對齊的直角三角形](#23-靠右對齊的直角三角形必考) | 【必考】 | n - i 個空格、i 個星號 |
| 2.4 | [置中金字塔](#24-置中金字塔必考) | 【必考】 | n - i 個空格、2i - 1 個星號 |
| 2.5 | [倒金字塔](#25-倒金字塔必考) | 【必考】 | i - 1 個空格、2(n - i) + 1 個星號 |
| 2.6 | [菱形](#26-菱形必考) | 【必考】 | 上半部是金字塔，下半部是少一行的倒金字塔 |
| 2.7 | [空心直角三角形](#27-空心直角三角形必考) | 【必考】 | 第一行、最後一行、中間行（頭尾星號 + i - 2 個空格）分開處理 |
| 2.8 | [數字三角形](#28-數字三角形必考) | 【必考】 | 印出 1 到 i |
| 2.9 | [巴斯卡三角形](#29-巴斯卡三角形常考) | 【常考】 | 每個數字 = 左上 + 右上 |
| 2.10 | [正方形與空心正方形](#210-正方形與空心正方形必考) | 【必考】 | 空心：第一行、最後一行全滿，中間頭尾星號 + n - 2 個空格 |
| 2.11 | [九九乘法表](#211-九九乘法表必考) | 【必考】 | 第 i 行有 i 項：1×i 到 i×i |

---

## 推導方法（每一題都用這五步）

**第 1 步：用 · 把 n = 4 的圖畫出來**。空格看不見，一定要畫成看得見的點，不然數不出來。

```text
···*
··***
·*****
*******
```

**第 2 步：列表**。每一行數三個數字：第幾行（i）、前面幾個空格、幾個符號。

| 第 i 行 | 前面空格 | 符號數 |
|---|---|---|
| 1 | 3 | 1 |
| 2 | 2 | 3 |
| 3 | 1 | 5 |
| 4 | 0 | 7 |

**第 3 步：每一欄找公式**。印圖形的欄位幾乎都是「每行固定增加或減少幾個」（等差數列），公式只有一種寫法：

> **公式 = 第 1 行的值 + (i - 1) × 每行變化多少**

例如「符號數」：第 1 行是 1，每行多 2，所以是 1 + (i - 1) × 2 = 2i - 1。「前面空格」：第 1 行是 n - 1，每行少 1，所以是 (n - 1) + (i - 1) × (-1) = n - i。

常見的六種（n = 4），背起來可以省很多時間：

<!-- gen: table((["公式", "i = 1, 2, 3, 4 時", "長相"], [[name, ", ".join(str(f(i)) for i in range(1, 5)), look] for name, f, look in [("i", lambda i: i, "從 1 往上數"), ("n - i + 1", lambda i: 4 - i + 1, "從 n 往下數"), ("n - i", lambda i: 4 - i, "從 n - 1 數到 0"), ("i - 1", lambda i: i - 1, "從 0 往上數"), ("2i - 1", lambda i: 2 * i - 1, "奇數往上"), ("2(n - i) + 1", lambda i: 2 * (4 - i) + 1, "奇數往下")]])) -->

| 公式 | i = 1, 2, 3, 4 時 | 長相 |
|---|---|---|
| i | 1, 2, 3, 4 | 從 1 往上數 |
| n - i + 1 | 4, 3, 2, 1 | 從 n 往下數 |
| n - i | 3, 2, 1, 0 | 從 n - 1 數到 0 |
| i - 1 | 0, 1, 2, 3 | 從 0 往上數 |
| 2i - 1 | 1, 3, 5, 7 | 奇數往上 |
| 2(n - i) + 1 | 7, 5, 3, 1 | 奇數往下 |

<!-- /gen -->

**第 4 步：寫程式**。外層迴圈跑每一行（`i` 從 1 到 n），每一行印「空格數」個空格、「符號數」個符號。每種圖形都有兩種寫法：

| 寫法 | 一行怎麼印 | 什麼時候用 |
|---|---|---|
| 巢狀迴圈 | 內層迴圈一次印一個字元，用 `print(..., end="")` 不換行，整行印完再 `print()` 換行 | 面試官說「不要用字串乘法」，或要你示範迴圈 |
| 字串乘法 | `" " * 空格數 + "*" * 符號數`，一次印一整行 | 預設用這個：短、不容易寫錯 |

**第 5 步：驗算**。把 i = 1 和 i = n 代進公式，對照圖的第一行和最後一行；再想 n = 1 和 n = 0 會印出什麼。

> 這章的 `i` 都從 1 開始（`range(1, n + 1)`），讓程式裡的 `i` 和表格的「第 i 行」是同一個數字。如果用 `range(n)` 讓 `i` 從 0 開始，每個公式都要跟著改（例如符號數變成 `2 * i + 1`），很容易在這裡差一。

---

## 2.1 直角三角形【必考】

<!-- solution: ch02_01_right_triangle -->

> 練習：[`practice/ch02_01_right_triangle.py`](practice/ch02_01_right_triangle.py) · 自我檢查：`python3 scripts/check.py ch02_01`

### 1. 題目

印出 n 行的直角三角形：第 i 行印 i 個星號。n = 4 時要印出：

<!-- gen: printed(right_triangle_mul(4)) -->

```text
*
**
***
****
```

<!-- /gen -->

### 2. 開口先確認

<details>
<summary>要先確認的事</summary>

**容易看錯的地方**

- 星號之間有沒有空格？`***` 和 `* * *` 是不同的題目，寬度和公式都會變。
- 直角在左下還是右下？右下是 [2.3 靠右對齊](#23-靠右對齊的直角三角形必考)，要多印空格。

**該反問的邊界**

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| n 是行數嗎？ | 有些題目給的是底邊寬度 | n 是行數 |
| 要直接印出來，還是回傳字串？ | 回傳字串要自己處理換行（見追問 2） | 直接 print |
| n = 0 或負數呢？ | 決定要不要特別處理 | 什麼都不印（`range` 會是空的，不用特別寫） |

</details>

### 3. 規律與做法

- **第 i 行印 i 個星號**，i 從 1 到 n。
- 外層迴圈：`for i in range(1, n + 1)`，跑 n 行。
- 每一行：巢狀迴圈版用內層迴圈跑 i 次、每次印一個星號；字串乘法版直接 `"*" * i`。

### 4. 程式

**解法一：巢狀迴圈**

```python
def right_triangle_loop(n):
    for i in range(1, n + 1):
        for j in range(i):
            print("*", end="")
        print()
```

- `print("*", end="")`：`print` 預設印完會換行，`end=""` 讓它不換行，星號才會接在同一行。
- 內層迴圈結束後的 `print()`：什麼都不印、只換行，這一行才算結束。
- 內層的 `j` 只是用來數次數，值本身用不到。

```python
right_triangle_loop(4)
```

<!-- output -->
```text
*
**
***
****
```
<!-- /output -->

**解法二：字串乘法**

```python
def right_triangle_mul(n):
    for i in range(1, n + 1):
        print("*" * i)
```

`"*" * i` 會得到 i 個星號接在一起的字串，一行就寫完。

```python
right_triangle_mul(5)
```

<!-- output -->
```text
*
**
***
****
*****
```
<!-- /output -->

### 5. 複雜度

- 時間：總共印 1 + 2 + … + n = n(n + 1) / 2 個星號，是 **O(n²)**。
- 空間：巢狀迴圈版 O(1)；字串乘法版每次產生一行字串，最長 n 個字元，是 O(n)。

**一句話怎麼講**：「總共要印大約 n 平方除以 2 個星號，所以時間是 O(n²)，這是輸出本身的大小，沒辦法更少。」

### 6. 常見錯誤

**錯誤 1：外層用 `range(n)`，i 從 0 開始**

<details>
<summary>程式和執行結果</summary>

```python
def right_triangle_from_zero(n):
    for i in range(n):
        print("*" * i)

right_triangle_from_zero(4)
print("---")
```

<!-- output -->
```text

*
**
***
---
```
<!-- /output -->

</details>

第一行印 0 個星號（空行），最後一行只有 3 個。要嘛 `range(1, n + 1)`，要嘛保留 `range(n)` 但改成 `"*" * (i + 1)`，**不要混用**。

**錯誤 2：忘了 `end=""`**

<details>
<summary>程式和執行結果</summary>

```python
def right_triangle_no_end(n):
    for i in range(1, n + 1):
        for j in range(i):
            print("*")
        print()

right_triangle_no_end(2)
```

<!-- output -->
```text
*

*
*
```
<!-- /output -->

</details>

每個星號都自己一行，中間還夾著 `print()` 印出的空行。

**錯誤 3：忘了換行的 `print()`**

<details>
<summary>程式和執行結果</summary>

```python
def right_triangle_no_newline(n):
    for i in range(1, n + 1):
        for j in range(i):
            print("*", end="")

right_triangle_no_newline(3)
print()
```

<!-- output -->
```text
******
```
<!-- /output -->

</details>

所有星號擠在同一行（1 + 2 + 3 = 6 個）。

### 7. 追問與變化題

**追問 1：星號之間要空一格（`* * *`），而且行尾不能有空格？**

<details>
<summary>答案</summary>

用 `" ".join(...)` 把 i 個星號用空格接起來，空格只會出現在星號「之間」：

```python
def right_triangle_spaced(n):
    for i in range(1, n + 1):
        print(" ".join("*" * i))

right_triangle_spaced(4)
```

<!-- output -->
```text
*
* *
* * *
* * * *
```
<!-- /output -->

`" ".join("***")` 會把字串的每個字元用空格接起來，得到 `* * *`。如果寫成 `print("* " * i)`，每行尾巴會多一個空格，肉眼看不出來，但自動測試會判錯。

</details>

**追問 2：不要印出來，改成回傳整個圖形的字串？**

<details>
<summary>答案</summary>

每一行先放進 list，最後用 `"\n".join` 接起來：

```python
def right_triangle_text(n):
    lines = []
    for i in range(1, n + 1):
        lines.append("*" * i)
    return "\n".join(lines)

text = right_triangle_text(3)
print(repr(text))
print(text)
```

<!-- output -->
```text
'*\n**\n***'
*
**
***
```
<!-- /output -->

`repr` 讓你看到換行符號 `\n` 只在行與行之間，最後沒有多一個換行。要不要最後的換行，先跟面試官確認。

</details>

**追問 3：可以用 `while` 寫嗎？**

<details>
<summary>答案</summary>

可以，但要自己管 `i` 的起點、條件和遞增，三個都不能漏：

```python
def right_triangle_while(n):
    i = 1
    while i <= n:
        print("*" * i)
        i += 1

right_triangle_while(3)
```

<!-- output -->
```text
*
**
***
```
<!-- /output -->

忘了 `i += 1` 會變成無窮迴圈。知道要跑幾次的時候，`for` 比較不容易出錯。

</details>

### 8. 邊寫邊講的講稿

我先確認一下題目：輸入 n，印出 n 行的直角三角形，第一行一個星號，每一行多一個，直角在左下角。星號中間不用空格，直接印出來就好，對嗎？n 等於零的話就什麼都不印。

我先用 n 等於四畫出來，然後列一張表：第一行一個星號，第二行兩個，第三行三個，第四行四個，前面都沒有空格。所以規律很直接，第 i 行就印 i 個星號。

做法是外層迴圈讓 i 從一跑到 n，代表第幾行。我讓 i 從一開始，這樣程式裡的 i 跟表格的第 i 行是同一個數字，公式不用再加減一。每一行我先用最基本的寫法：內層迴圈跑 i 次，每次印一個星號，print 的 end 設成空字串，讓星號接在同一行；內層跑完再呼叫一次空的 print 換行。

如果可以用字串乘法，我會寫得更短：每一行直接印星號乘以 i，一行就寫完，也比較不會在換行的地方出錯。

我用 n 等於三走一遍巢狀迴圈的版本。i 等於一，內層跑一次，印一個星號，然後換行；i 等於二，內層跑兩次，印兩個星號，換行；i 等於三，印三個，換行。印出來是一、二、三個星號，跟預期一樣。再檢查邊界，n 等於零的時候 range 是空的，什麼都不印；n 等於一的時候只印一個星號。

複雜度的部分，總共要印一加二一直加到 n 個星號，大約是 n 平方除以二，所以時間是 O(n²)，這是輸出本身的大小，沒辦法更少。空間的話，巢狀迴圈版是 O(1)，字串乘法版每次會產生一行字串，是 O(n)。

---

## 2.2 倒直角三角形【必考】

<!-- solution: ch02_02_inverted_triangle -->

> 練習：[`practice/ch02_02_inverted_triangle.py`](practice/ch02_02_inverted_triangle.py) · 自我檢查：`python3 scripts/check.py ch02_02`

### 1. 題目

印出 n 行的倒直角三角形：第 1 行 n 個星號，每行少一個。n = 4 時要印出：

<!-- gen: printed(inverted_triangle_mul(4)) -->

```text
****
***
**
*
```

<!-- /gen -->

### 2. 開口先確認

<details>
<summary>要先確認的事</summary>

**容易看錯的地方**

- 最後一行是 1 個星號，不是 0 個。公式寫成 `n - i` 會少一行（見常見錯誤 1）。

**該反問的邊界**

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 第一行是 n 個嗎？ | 確認 n 是行數也是最寬那行的寬度 | 是 |
| n = 0？ | | 什麼都不印 |

</details>

### 3. 規律與做法

兩種想法都可以，選一種講清楚：

| 想法 | 外層迴圈 | 符號數 |
|---|---|---|
| i 照常從 1 跑到 n，符號數用公式算 | `range(1, n + 1)` | `n - i + 1` |
| 讓 i 從 n 倒著跑到 1，符號數就是 i | `range(n, 0, -1)` | `i` |

主解法用第一種：跟其他圖形一樣「i 是第幾行」，推導方法不用換。第二種放在追問。

### 4. 程式

**解法一：巢狀迴圈**

```python
def inverted_triangle_loop(n):
    for i in range(1, n + 1):
        for j in range(n - i + 1):
            print("*", end="")
        print()
```

```python
inverted_triangle_loop(4)
```

<!-- output -->
```text
****
***
**
*
```
<!-- /output -->

**解法二：字串乘法**

```python
def inverted_triangle_mul(n):
    for i in range(1, n + 1):
        print("*" * (n - i + 1))
```

```python
inverted_triangle_mul(5)
```

<!-- output -->
```text
*****
****
***
**
*
```
<!-- /output -->

### 5. 複雜度

時間 O(n²)（總共印 n + (n - 1) + … + 1 個星號），空間 O(1) 或 O(n)（字串乘法版的一行字串）。

**一句話怎麼講**：「總共印大約 n 平方除以 2 個星號，時間 O(n²)。」

### 6. 常見錯誤

**錯誤 1：符號數寫成 `n - i`**

<details>
<summary>程式和執行結果</summary>

```python
def inverted_triangle_minus_one(n):
    for i in range(1, n + 1):
        print("*" * (n - i))

inverted_triangle_minus_one(4)
print("---")
```

<!-- output -->
```text
***
**
*

---
```
<!-- /output -->

</details>

第一行只有 3 個，最後一行是 0 個（空行）。代 i = 1 和 i = n 驗算就會發現。

**錯誤 2：倒著跑卻忘了 step**

<details>
<summary>程式和執行結果</summary>

```python
def inverted_triangle_no_step(n):
    for i in range(n, 0):
        print("*" * i)

inverted_triangle_no_step(4)
print("---")
```

<!-- output -->
```text
---
```
<!-- /output -->

</details>

`range(4, 0)` 是空的：step 預設是 +1，從 4 往上數永遠到不了 0，所以什麼都沒印。倒著數一定要寫 `range(n, 0, -1)`。

### 7. 追問與變化題

**追問 1：用倒著跑的 `range` 寫？**

<details>
<summary>答案</summary>

```python
def inverted_triangle_reverse_range(n):
    for i in range(n, 0, -1):
        print("*" * i)

inverted_triangle_reverse_range(4)
```

<!-- output -->
```text
****
***
**
*
```
<!-- /output -->

`range(n, 0, -1)` 是 n、n-1、…、1，不含 0。

</details>

**追問 2：先印正的再印倒的，變成一個「橫躺的三角形」？**

<details>
<summary>答案</summary>

正三角形跑 1 到 n，倒三角形從 n - 1 開始（中間最長那行只印一次）：

```python
def sideways_triangle(n):
    for i in range(1, n + 1):
        print("*" * i)
    for i in range(n - 1, 0, -1):
        print("*" * i)

sideways_triangle(3)
```

<!-- output -->
```text
*
**
***
**
*
```
<!-- /output -->

這就是 [2.6 菱形](#26-菱形必考) 的簡化版。

</details>

### 8. 邊寫邊講的講稿

我先確認題目：印出 n 行的倒三角形，第一行 n 個星號，每一行少一個，最後一行是一個星號，對嗎？

我用 n 等於四列表：第一行四個，第二行三個，第三行兩個，第四行一個，前面都沒有空格。符號數從 n 開始每行少一，套公式就是第一行的 n，加上 i 減一乘以負一，整理起來是 n 減 i 加一。我驗算一下，i 等於一的時候是 n，i 等於 n 的時候是一，跟圖一樣。

程式的部分，外層 i 從一跑到 n，每一行印 n 減 i 加一個星號。我先寫巢狀迴圈：內層跑 n 減 i 加一次，每次印一個星號不換行，跑完再換行。如果可以用字串乘法，就直接印星號乘以 n 減 i 加一。

我用 n 等於三走一遍字串乘法的版本：i 等於一，印三個；i 等於二，印兩個；i 等於三，印一個。對。n 等於零的時候 range 是空的，不會印任何東西。

這裡最容易錯的是把公式寫成 n 減 i，那樣第一行會少一個、最後一行變成空行，所以我寫完一定會把第一行和最後一行代進去檢查。另一種寫法是讓 i 從 n 倒著跑到一，直接印 i 個星號，但要記得 range 的第三個參數寫負一，不然 range 會是空的。

複雜度是 O(n²)，因為總共印了大約 n 平方除以二個星號。

---

## 2.3 靠右對齊的直角三角形【必考】

<!-- solution: ch02_03_right_aligned_triangle -->

> 練習：[`practice/ch02_03_right_aligned_triangle.py`](practice/ch02_03_right_aligned_triangle.py) · 自我檢查：`python3 scripts/check.py ch02_03`

### 1. 題目

印出 n 行、靠右對齊的直角三角形（直角在右下）。n = 4 時要印出：

<!-- gen: printed(right_aligned_mul(4)) -->

```text
   *
  **
 ***
****
```

<!-- /gen -->

### 2. 開口先確認

<details>
<summary>要先確認的事</summary>

**容易看錯的地方**

- 靠右對齊是靠**前面的空格**推出來的。前面的空格要印，行尾不要補空格。

**該反問的邊界**

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 每行總寬度是 n 嗎？ | 決定空格數 | 是，最後一行剛好 n 個星號、沒有空格 |
| 行尾可以有空格嗎？ | 看不見，但自動測試會判錯 | 不行 |

</details>

### 3. 規律與做法

**第 i 行 = n - i 個空格 + i 個星號**。每一行先印空格、再印星號。

### 4. 程式

**解法一：巢狀迴圈**（兩個內層迴圈，先空格後星號）

```python
def right_aligned_loop(n):
    for i in range(1, n + 1):
        for j in range(n - i):
            print(" ", end="")
        for j in range(i):
            print("*", end="")
        print()
```

```python
right_aligned_loop(4)
```

<!-- output -->
```text
   *
  **
 ***
****
```
<!-- /output -->

**解法二：字串乘法**

```python
def right_aligned_mul(n):
    for i in range(1, n + 1):
        print(" " * (n - i) + "*" * i)
```

```python
right_aligned_mul(5)
```

<!-- output -->
```text
    *
   **
  ***
 ****
*****
```
<!-- /output -->

### 5. 複雜度

時間 O(n²)：每一行都印 n 個字元（空格也算），共 n 行。空間 O(1) 或 O(n)。

**一句話怎麼講**：「每一行印 n 個字元、共 n 行，時間 O(n²)。」

### 6. 常見錯誤

**錯誤 1：`print` 用逗號把空格和星號隔開**

<details>
<summary>程式和執行結果</summary>

```python
def right_aligned_comma(n):
    for i in range(1, n + 1):
        print(" " * (n - i), "*" * i)

right_aligned_comma(4)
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

`print(a, b)` 會在 a 和 b **之間自動多印一個空格**，所以每一行都多了一格，最後一行也被推到右邊。要接字串用 `+`，或寫 `print(a, b, sep="")`。

**錯誤 2：空格數寫成 `n - i + 1`**

<details>
<summary>程式和執行結果</summary>

```python
def right_aligned_extra_space(n):
    for i in range(1, n + 1):
        print(" " * (n - i + 1) + "*" * i)

right_aligned_extra_space(3)
print("---")
right_aligned_mul(3)
```

<!-- output -->
```text
   *
  **
 ***
---
  *
 **
***
```
<!-- /output -->

</details>

形狀看起來一樣，但整個往右偏了一格，最後一行前面多了一個空格。印圖形時肉眼很難看出來，要用「每行總寬度 = n」去檢查。

### 7. 追問與變化題

**追問 1：有沒有內建的方法可以靠右？**

<details>
<summary>答案</summary>

字串的 `rjust(寬度)` 會在左邊補空格補到指定寬度：

```python
def right_aligned_rjust(n):
    for i in range(1, n + 1):
        print(("*" * i).rjust(n))

right_aligned_rjust(4)
```

<!-- output -->
```text
   *
  **
 ***
****
```
<!-- /output -->

面試時可以提，但還是要會手算空格數，因為置中、菱形這些圖形都靠同一套推導。

</details>

**追問 2：倒過來，靠右的倒三角形？**

<details>
<summary>答案</summary>

列表：空格 0、1、2、3（i - 1），星號 4、3、2、1（n - i + 1）：

```python
def right_aligned_inverted(n):
    for i in range(1, n + 1):
        print(" " * (i - 1) + "*" * (n - i + 1))

right_aligned_inverted(4)
```

<!-- output -->
```text
****
 ***
  **
   *
```
<!-- /output -->

</details>

### 8. 邊寫邊講的講稿

我先確認題目：印出 n 行的直角三角形，但是靠右對齊，直角在右下角。每一行的總寬度是 n，行尾不需要補空格，對嗎？

我用 n 等於四畫出來，空格我用點標出來。第一行三個空格一個星號，第二行兩個空格兩個星號，第三行一個空格三個星號，第四行沒有空格四個星號。列成表之後，星號數就是 i；空格從 n 減一開始每行少一，所以是 n 減 i。我檢查一下，每一行空格加星號都是 n，這個公式是對的。

程式的部分，外層 i 從一跑到 n。每一行先印 n 減 i 個空格，再印 i 個星號。巢狀迴圈的寫法是用兩個內層迴圈，第一個跑 n 減 i 次印空格，第二個跑 i 次印星號，都不換行，最後再換行。字串乘法的寫法就是空白乘以 n 減 i，加上星號乘以 i，一次印出來。

這裡我要注意一件事，兩段字串要用加號接，不能用 print 的逗號隔開，因為 print 會在兩個參數中間自動多印一個空格，整個圖會往右偏一格。

我用 n 等於三走一遍：i 等於一，兩個空格一個星號；i 等於二，一個空格兩個星號；i 等於三，零個空格三個星號。最後一行剛好頂到最左邊，對。n 等於零什麼都不印。

複雜度是 O(n²)，因為每一行印 n 個字元，共 n 行。

---

## 2.4 置中金字塔【必考】

<!-- solution: ch02_04_pyramid -->

> 練習：[`practice/ch02_04_pyramid.py`](practice/ch02_04_pyramid.py) · 自我檢查：`python3 scripts/check.py ch02_04`

### 1. 題目

印出 n 行的置中金字塔。n = 4 時要印出：

<!-- gen: printed(pyramid_mul(4)) -->

```text
   *
  ***
 *****
*******
```

<!-- /gen -->

### 2. 開口先確認

<details>
<summary>要先確認的事</summary>

**容易看錯的地方**

- 每行的星號是**奇數**個（1、3、5、7），不是 1、2、3、4。每行左右各多一個，才會對稱。
- 星號之間有沒有空格？`* * *` 那種金字塔的公式不同（見追問 1）。

**該反問的邊界**

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| n 是行數，還是最底層的寬度？ | 底層寬度是 2n - 1 | n 是行數 |
| 行尾要補空格讓每行一樣寬嗎？ | 通常不用，補了反而測試不過 | 不補 |

</details>

### 3. 規律與做法

**第 i 行 = n - i 個空格 + 2i - 1 個星號**。最底層（i = n）沒有空格、有 2n - 1 個星號，就是整個金字塔的寬度。

### 4. 程式

**解法一：巢狀迴圈**

```python
def pyramid_loop(n):
    for i in range(1, n + 1):
        for j in range(n - i):
            print(" ", end="")
        for j in range(2 * i - 1):
            print("*", end="")
        print()
```

```python
pyramid_loop(4)
```

<!-- output -->
```text
   *
  ***
 *****
*******
```
<!-- /output -->

**解法二：字串乘法**

```python
def pyramid_mul(n):
    for i in range(1, n + 1):
        print(" " * (n - i) + "*" * (2 * i - 1))
```

```python
pyramid_mul(5)
```

<!-- output -->
```text
    *
   ***
  *****
 *******
*********
```
<!-- /output -->

### 5. 複雜度

時間 O(n²)：共 n 行，每行最多 2n - 1 個字元。空間 O(1) 或 O(n)。

**一句話怎麼講**：「n 行、每行最多 2n - 1 個字元，所以是 O(n²)。」

### 6. 常見錯誤

**錯誤 1：星號數寫成 `2 * i`**

<details>
<summary>程式和執行結果</summary>

```python
def pyramid_even(n):
    for i in range(1, n + 1):
        print(" " * (n - i) + "*" * (2 * i))

pyramid_even(4)
```

<!-- output -->
```text
   **
  ****
 ******
********
```
<!-- /output -->

</details>

每行都是偶數個，沒有正中間那一顆，頂端是兩個星號，整個圖歪向右邊。

**錯誤 2：行尾也補了空格**

<details>
<summary>程式和執行結果</summary>

```python
def pyramid_trailing(n):
    for i in range(1, n + 1):
        line = " " * (n - i) + "*" * (2 * i - 1) + " " * (n - i)
        print(repr(line))

pyramid_trailing(3)
```

<!-- output -->
```text
'  *  '
' *** '
'*****'
```
<!-- /output -->

</details>

這裡為了看見空格，印的是 `repr(line)`。直接 `print(line)` 時看起來和正確答案一模一樣，但每行尾巴多了空格。自動測試逐字比對時會判錯；面試官看共用編輯器的輸出也可能發現。

### 7. 追問與變化題

**追問 1：星號之間有空格的金字塔？**

<details>
<summary>答案</summary>

重新列表：第 i 行是 i 個星號、中間用空格隔開，寬度是 2i - 1；前面空格一樣是 n - i：

```python
def pyramid_spaced(n):
    for i in range(1, n + 1):
        print(" " * (n - i) + " ".join("*" * i))

pyramid_spaced(4)
```

<!-- output -->
```text
   *
  * *
 * * *
* * * *
```
<!-- /output -->

星號數從 2i - 1 變成 i，但每行寬度沒變，所以前面的空格公式不用改。

</details>

**追問 2：可以用 `center()` 嗎？**

<details>
<summary>答案</summary>

`str.center(寬度)` 會在兩邊補空格，所以**行尾會有空格**，要再 `rstrip()` 去掉：

```python
def pyramid_center(n):
    for i in range(1, n + 1):
        print(("*" * (2 * i - 1)).center(2 * n - 1).rstrip())

pyramid_center(4)
print(repr(("*").center(7)))
```

<!-- output -->
```text
   *
  ***
 *****
*******
'   *   '
```
<!-- /output -->

能說出「center 會在右邊也補空格」是加分點。

</details>

**追問 3：空心金字塔？**

<details>
<summary>答案</summary>

跟 [2.7 空心三角形](#27-空心直角三角形必考) 同一個想法：第一行一顆、最後一行全滿，中間的行只有頭尾兩顆，中間空格數 = 星號總數 - 2 = 2i - 3：

```python
def hollow_pyramid(n):
    for i in range(1, n + 1):
        if i == 1:
            print(" " * (n - 1) + "*")
        elif i == n:
            print("*" * (2 * n - 1))
        else:
            print(" " * (n - i) + "*" + " " * (2 * i - 3) + "*")

hollow_pyramid(4)
```

<!-- output -->
```text
   *
  * *
 *   *
*******
```
<!-- /output -->

</details>

### 8. 邊寫邊講的講稿

我先確認題目：印出 n 行的置中金字塔，第一行一顆星在正中間，每往下一行左右各多一顆，n 是行數，行尾不補空格，對嗎？

我用 n 等於四畫出來，空格用點標。第一行三個空格一顆星，第二行兩個空格三顆星，第三行一個空格五顆星，第四行沒有空格七顆星。

接著從表找公式。星號是一、三、五、七，第一行是一、每行多二，所以是一加上 i 減一乘以二，也就是二 i 減一。空格是三、二、一、零，從 n 減一開始每行少一，是 n 減 i。這裡可以順便說明為什麼空格只少一、星號卻多二：因為星號是左右各多一顆，左邊多的那顆剛好佔掉一個空格。

程式的部分，外層 i 從一跑到 n，每一行先印 n 減 i 個空格，再印二 i 減一個星號。巢狀迴圈版就是兩個內層迴圈分別印空格和星號；字串乘法版是空白乘 n 減 i，加上星號乘二 i 減一，一行印出來。行尾我不補空格。

我用 n 等於三驗算：i 等於一，兩個空格一顆星；i 等於二，一個空格三顆星；i 等於三，零個空格五顆星。最底層五顆，就是二 n 減一，金字塔的寬度是對的。

這題最常見的錯是星號寫成二 i，變成偶數就沒有正中間那顆，整個會歪。複雜度是 O(n²)，因為有 n 行，每行最多二 n 減一個字元。

---

## 2.5 倒金字塔【必考】

<!-- solution: ch02_05_inverted_pyramid -->

> 練習：[`practice/ch02_05_inverted_pyramid.py`](practice/ch02_05_inverted_pyramid.py) · 自我檢查：`python3 scripts/check.py ch02_05`

### 1. 題目

印出 n 行的倒金字塔（金字塔上下顛倒）。n = 4 時要印出：

<!-- gen: printed(inverted_pyramid_mul(4)) -->

```text
*******
 *****
  ***
   *
```

<!-- /gen -->

### 2. 開口先確認

<details>
<summary>要先確認的事</summary>

**容易看錯的地方**

- 第一行最寬，是 2n - 1 個星號；最後一行是 1 個，前面有 n - 1 個空格。

**該反問的邊界**

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| n 是行數嗎？ | 跟金字塔一樣 | 是 |
| 行尾補空格嗎？ | | 不補 |

</details>

### 3. 規律與做法

**第 i 行 = i - 1 個空格 + 2(n - i) + 1 個星號**。

另一種想法：倒金字塔就是把金字塔的行「倒著印」。讓 i 從 n 跑回 1，直接沿用金字塔的公式（n - i 個空格、2i - 1 個星號），見追問 1。兩種都對，面試時挑一種講清楚。

### 4. 程式

**解法一：巢狀迴圈**

```python
def inverted_pyramid_loop(n):
    for i in range(1, n + 1):
        for j in range(i - 1):
            print(" ", end="")
        for j in range(2 * (n - i) + 1):
            print("*", end="")
        print()
```

```python
inverted_pyramid_loop(4)
```

<!-- output -->
```text
*******
 *****
  ***
   *
```
<!-- /output -->

**解法二：字串乘法**

```python
def inverted_pyramid_mul(n):
    for i in range(1, n + 1):
        print(" " * (i - 1) + "*" * (2 * (n - i) + 1))
```

```python
inverted_pyramid_mul(5)
```

<!-- output -->
```text
*********
 *******
  *****
   ***
    *
```
<!-- /output -->

### 5. 複雜度

時間 O(n²)，空間 O(1) 或 O(n)。

**一句話怎麼講**：「n 行、每行最多 2n - 1 個字元，時間 O(n²)。」

### 6. 常見錯誤

**錯誤 1：符號數寫成 `2 * (n - i)`，少了 +1**

<details>
<summary>程式和執行結果</summary>

```python
def inverted_pyramid_even(n):
    for i in range(1, n + 1):
        print(" " * (i - 1) + "*" * (2 * (n - i)))

inverted_pyramid_even(4)
print("---")
```

<!-- output -->
```text
******
 ****
  **

---
```
<!-- /output -->

</details>

變成偶數個，而且最後一行是 0 個星號（空行）。

**錯誤 2：空格沿用金字塔的 `n - i`**

<details>
<summary>程式和執行結果</summary>

```python
def inverted_pyramid_wrong_spaces(n):
    for i in range(1, n + 1):
        print(" " * (n - i) + "*" * (2 * (n - i) + 1))

inverted_pyramid_wrong_spaces(4)
```

<!-- output -->
```text
   *******
  *****
 ***
*
```
<!-- /output -->

</details>

空格和星號同時變少，右邊界一路往左縮，整個圖歪向左下，不是置中。圖形換了方向，兩個公式都要重新推。

### 7. 追問與變化題

**追問 1：用金字塔的公式，讓 i 倒著跑？**

<details>
<summary>答案</summary>

```python
def inverted_pyramid_reverse(n):
    for i in range(n, 0, -1):
        print(" " * (n - i) + "*" * (2 * i - 1))

inverted_pyramid_reverse(4)
```

<!-- output -->
```text
*******
 *****
  ***
   *
```
<!-- /output -->

這裡的 i 不再是「第幾行」，而是「這一行對應金字塔的第幾行」。講的時候要說清楚 i 代表什麼。

</details>

**追問 2：正金字塔接倒金字塔？**

<details>
<summary>答案</summary>

就是 [2.6 菱形](#26-菱形必考)，注意中間最寬的那一行只能印一次。

</details>

### 8. 邊寫邊講的講稿

我先確認題目：倒過來的金字塔，第一行最寬，往下每行左右各少一顆，最後一行一顆星在正中間，n 是行數，對嗎？

我用 n 等於四列表。第一行沒有空格七顆星，第二行一個空格五顆星，第三行兩個空格三顆星，第四行三個空格一顆星。

空格是零、一、二、三，第一行是零、每行多一，所以是 i 減一。星號是七、五、三、一，第一行是二 n 減一、每行少二，套公式是二 n 減一，加上 i 減一乘以負二，整理成二乘以 n 減 i 再加一。我驗算最後一行，i 等於 n，空格 n 減一，星號一顆，對。

程式一樣是外層 i 從一跑到 n，每行先印 i 減一個空格，再印二乘 n 減 i 加一個星號。巢狀迴圈就是兩個內層迴圈，字串乘法就是兩段字串相加。

我用 n 等於三走一遍：i 等於一，零個空格五顆星；i 等於二，一個空格三顆星；i 等於三，兩個空格一顆星。對。

另外也可以把它當成金字塔倒著印，讓 i 從 n 跑回一，直接用金字塔的公式。但我會先說清楚這時候 i 代表的是對應金字塔的第幾行。複雜度一樣是 O(n²)。

---

## 2.6 菱形【必考】

<!-- solution: ch02_06_diamond -->

> 練習：[`practice/ch02_06_diamond.py`](practice/ch02_06_diamond.py) · 自我檢查：`python3 scripts/check.py ch02_06`

### 1. 題目

n 是上半部（含中間最寬那行）的行數，總共印 2n - 1 行。n = 4 時要印出：

<!-- gen: printed(diamond_mul(4)) -->

```text
   *
  ***
 *****
*******
 *****
  ***
   *
```

<!-- /gen -->

### 2. 開口先確認

<details>
<summary>要先確認的事</summary>

**容易看錯的地方**

- **n 指的是什麼**：上半部的行數？總行數？最寬那行的星號數？這題最需要先問。題目給的如果是總行數 m（一定是奇數），上半部就是 n = (m + 1) // 2。
- 中間最寬的那一行只能印一次。

**該反問的邊界**

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| n 是上半部的行數，還是總行數？ | 差很多 | 上半部的行數，總共 2n - 1 行 |
| n = 1？ | | 只有一顆星 |
| 行尾補空格嗎？ | | 不補 |

</details>

### 3. 規律與做法

| 部分 | i 怎麼跑 | 每一行 |
|---|---|---|
| 上半部 | `range(1, n + 1)`：1、2、…、n | n - i 個空格 + 2i - 1 個星號 |
| 下半部 | `range(n - 1, 0, -1)`：n - 1、…、1 | 同上 |

兩段迴圈的內容完全一樣，只有 i 的範圍不同。

### 4. 程式

**解法一：巢狀迴圈**

```python
def diamond_loop(n):
    for i in range(1, n + 1):
        for j in range(n - i):
            print(" ", end="")
        for j in range(2 * i - 1):
            print("*", end="")
        print()
    for i in range(n - 1, 0, -1):
        for j in range(n - i):
            print(" ", end="")
        for j in range(2 * i - 1):
            print("*", end="")
        print()
```

```python
diamond_loop(4)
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

**解法二：字串乘法**

```python
def diamond_mul(n):
    for i in range(1, n + 1):
        print(" " * (n - i) + "*" * (2 * i - 1))
    for i in range(n - 1, 0, -1):
        print(" " * (n - i) + "*" * (2 * i - 1))
```

```python
diamond_mul(5)
```

<!-- output -->
```text
    *
   ***
  *****
 *******
*********
 *******
  *****
   ***
    *
```
<!-- /output -->

### 5. 複雜度

時間 O(n²)：共 2n - 1 行，每行最多 2n - 1 個字元。空間 O(1) 或 O(n)。

**一句話怎麼講**：「大約 2n 行、每行最多 2n 個字元，還是 O(n²)。」

### 6. 常見錯誤

**錯誤 1：下半部從 n 開始，中間那行印了兩次**

<details>
<summary>程式和執行結果</summary>

```python
def diamond_double_middle(n):
    for i in range(1, n + 1):
        print(" " * (n - i) + "*" * (2 * i - 1))
    for i in range(n, 0, -1):
        print(" " * (n - i) + "*" * (2 * i - 1))

diamond_double_middle(3)
```

<!-- output -->
```text
  *
 ***
*****
*****
 ***
  *
```
<!-- /output -->

</details>

**錯誤 2：下半部的 `range` 忘了 `-1`**

<details>
<summary>程式和執行結果</summary>

```python
def diamond_no_step(n):
    for i in range(1, n + 1):
        print(" " * (n - i) + "*" * (2 * i - 1))
    for i in range(n - 1, 0):
        print(" " * (n - i) + "*" * (2 * i - 1))

diamond_no_step(3)
```

<!-- output -->
```text
  *
 ***
*****
```
<!-- /output -->

</details>

`range(2, 0)` 是空的，下半部完全沒印，只剩一個金字塔。

### 7. 追問與變化題

**追問 1：可以只用一個迴圈嗎？**

<details>
<summary>答案</summary>

可以。i 從 1 跑到 2n - 1，看「離中間那行有多遠」：d = |n - i|。距離 d 的那一行，前面有 d 個空格、星號是 2(n - d) - 1 個：

```python
def diamond_one_loop(n):
    for i in range(1, 2 * n):
        d = abs(n - i)
        print(" " * d + "*" * (2 * (n - d) - 1))

diamond_one_loop(4)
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

比較短，但 `abs` 這個想法不容易當場想到。面試時先寫兩段迴圈的版本，有時間再提這個。

</details>

**追問 2：題目給的是總行數（例如 7）？**

<details>
<summary>答案</summary>

總行數 m = 2n - 1，所以 n = (m + 1) // 2，算出來再呼叫原本的函式：

```python
rows = 7
diamond_mul((rows + 1) // 2)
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

m 是偶數時沒辦法畫出對稱的菱形，要先問面試官怎麼處理。

</details>

**追問 3：空心菱形？**

<details>
<summary>答案</summary>

每一行只印頭尾兩顆星（第一行和最後一行只有一顆），中間空格數 = 星號總數 - 2：

```python
def hollow_diamond(n):
    for i in list(range(1, n + 1)) + list(range(n - 1, 0, -1)):
        width = 2 * i - 1
        if width == 1:
            print(" " * (n - i) + "*")
        else:
            print(" " * (n - i) + "*" + " " * (width - 2) + "*")

hollow_diamond(4)
```

<!-- output -->
```text
   *
  * *
 *   *
*     *
 *   *
  * *
   *
```
<!-- /output -->

</details>

### 8. 邊寫邊講的講稿

我先確認題目，這題我想先問清楚 n 的意思：n 是上半部的行數，包含中間最寬那一行，所以總共是二 n 減一行，對嗎？如果給的是總行數，我會先換算成上半部的行數。

我用 n 等於四畫出來，然後列表。我發現前四行跟 n 等於四的金字塔完全一樣；後面三行剛好是金字塔的第三、第二、第一行倒過來。所以菱形就是一個金字塔，接一個少一行的倒金字塔。

金字塔的公式我已經有了：第 i 行是 n 減 i 個空格，加上二 i 減一個星號。所以程式分兩段。第一段 i 從一跑到 n，印上半部。第二段讓 i 從 n 減一倒著跑回一，用同一個公式印下半部。這裡要注意兩件事：第二段要從 n 減一開始，不然中間最寬那行會印兩次；range 倒著跑要寫負一的 step，不然 range 是空的。

我用 n 等於三走一遍。上半部 i 是一、二、三，印出一顆、三顆、五顆星，空格是二、一、零。下半部 i 是二、一，印出三顆和一顆，空格是一和二。總共五行，中間五顆只出現一次，對。n 等於一的時候上半部印一顆，下半部的 range 是空的，只有一顆星，也對。

複雜度是 O(n²)。如果有時間，我也可以只用一個迴圈，用每一行離中間有多遠來算空格和星號，但兩段迴圈的版本比較好講清楚。

---

## 2.7 空心直角三角形【必考】

<!-- solution: ch02_07_hollow_triangle -->

> 練習：[`practice/ch02_07_hollow_triangle.py`](practice/ch02_07_hollow_triangle.py) · 自我檢查：`python3 scripts/check.py ch02_07`

### 1. 題目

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

### 2. 開口先確認

<details>
<summary>要先確認的事</summary>

**容易看錯的地方**

- 第 2 行是 `**`（兩顆星中間沒有空格），因為那一行只有 2 個位置，頭尾就是全部。
- 最後一行（底邊）是滿的。
- 空心的「洞」是空格，行尾不要多印空格。

**該反問的邊界**

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 是直角三角形還是金字塔的空心版？ | 公式不同（金字塔版見 [2.4 追問 3](#24-置中金字塔必考)） | 直角三角形，直角在左下 |
| n = 1、2 怎麼印？ | 太小時沒有「洞」 | n = 1 一顆星；n = 2 是 `*`、`**` |

</details>

### 3. 規律與做法

有兩種想法：

| 想法 | 怎麼做 |
|---|---|
| 一行一行分類（字串乘法） | 第 1 行印 `*`；第 n 行印 n 顆；其他行印 `"*" + " " * (i - 2) + "*"` |
| 一格一格判斷（巢狀迴圈） | 第 i 行有 i 個位置 j = 1..i。**在邊上就印星號，不然印空格**。在邊上的條件：`j == 1`（左邊）、`j == i`（斜邊）、`i == n`（底邊） |

第二種想法很通用：空心正方形、空心菱形、X 形，都是「判斷這一格在不在邊上」。

### 4. 程式

**解法一：巢狀迴圈，每一格判斷**

```python
def hollow_triangle_loop(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            if j == 1 or j == i or i == n:
                print("*", end="")
            else:
                print(" ", end="")
        print()
```

```python
hollow_triangle_loop(5)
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

**解法二：字串乘法，一行一行分類**

```python
def hollow_triangle_mul(n):
    for i in range(1, n + 1):
        if i == 1:
            print("*")
        elif i == n:
            print("*" * n)
        else:
            print("*" + " " * (i - 2) + "*")
```

```python
hollow_triangle_mul(6)
```

<!-- output -->
```text
*
**
* *
*  *
*   *
******
```
<!-- /output -->

### 5. 複雜度

- 巢狀迴圈版：每一格都要判斷一次，總共 1 + 2 + … + n 格，O(n²)。
- 字串乘法版：一樣要產生 O(n²) 個字元。

**一句話怎麼講**：「三角形總共大約 n 平方除以 2 格，每格判斷一次，時間 O(n²)。」

### 6. 常見錯誤

**錯誤 1：第 1 行沒有特別處理**

<details>
<summary>程式和執行結果</summary>

```python
def hollow_triangle_no_first(n):
    for i in range(1, n + 1):
        if i == n:
            print("*" * n)
        else:
            print("*" + " " * (i - 2) + "*")

hollow_triangle_no_first(4)
```

<!-- output -->
```text
**
**
* *
****
```
<!-- /output -->

</details>

i = 1 時 `" " * (1 - 2)` 是 `" " * -1`，Python 不會報錯，而是得到空字串，所以第一行變成兩顆星。**字串乘上負數會得到空字串**，這種錯不會有錯誤訊息。

**錯誤 2：巢狀迴圈版漏了底邊的條件**

<details>
<summary>程式和執行結果</summary>

```python
def hollow_triangle_no_bottom(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            if j == 1 or j == i:
                print("*", end="")
            else:
                print(" ", end="")
        print()

hollow_triangle_no_bottom(4)
```

<!-- output -->
```text
*
**
* *
*  *
```
<!-- /output -->

</details>

底邊也變成空心的。寫完要對著圖檢查三條邊：左邊、斜邊、底邊各對應一個條件。

**錯誤 3：中間空格寫成 `i - 1`**

<details>
<summary>程式和執行結果</summary>

```python
def hollow_triangle_wide(n):
    for i in range(1, n + 1):
        if i == 1:
            print("*")
        elif i == n:
            print("*" * n)
        else:
            print("*" + " " * (i - 1) + "*")

hollow_triangle_wide(4)
```

<!-- output -->
```text
*
* *
*  *
****
```
<!-- /output -->

</details>

中間的行比該有的寬了一格，斜邊和底邊接不起來。中間空格 = 這一行的寬度 i - 頭尾 2 顆 = i - 2。

### 7. 追問與變化題

**追問 1：空心的倒三角形？**

<details>
<summary>答案</summary>

第 i 行寬度是 n - i + 1。第 1 行（頂邊）全滿、最後一行一顆，中間的行頭尾各一顆：

```python
def hollow_inverted_triangle(n):
    for i in range(1, n + 1):
        width = n - i + 1
        if i == 1:
            print("*" * n)
        elif width == 1:
            print("*")
        else:
            print("*" + " " * (width - 2) + "*")

hollow_inverted_triangle(5)
```

<!-- output -->
```text
*****
*  *
* *
**
*
```
<!-- /output -->

</details>

**追問 2：如果 n = 2，兩種寫法的第 2 行會一樣嗎？**

<details>
<summary>答案</summary>

會。第 2 行 i == n，兩種寫法都走「底邊」的分支，印兩顆星：

```python
hollow_triangle_loop(2)
print("---")
hollow_triangle_mul(2)
```

<!-- output -->
```text
*
**
---
*
**
```
<!-- /output -->

邊界值要主動拿出來試，這題的邊界是 n = 1、2（還沒有洞）和 n = 3（第一次出現中間行）。

</details>

### 8. 邊寫邊講的講稿

我先確認題目：印出 n 行的空心直角三角形，直角在左下，只印左邊、斜邊和底邊，裡面是空格，行尾不補空格，對嗎？n 是一或二的時候還沒有洞，就印成實心的。

我用 n 等於五畫出來，然後多數一欄中間空格。第一行一顆星。第二行兩顆，中間沒有空格。第三行頭尾兩顆，中間一個空格；第四行中間兩個空格。第五行是底邊，五顆全滿。所以中間的行，中間空格從零開始每行多一，是 i 減二。

我有兩種寫法。第一種是一行一行分類：第一行印一顆，最後一行印 n 顆，其他行印一顆星、i 減二個空格、再一顆星。這裡第一行一定要特別處理，因為 i 等於一的時候 i 減二是負一，Python 的字串乘上負數不會報錯，而是變成空字串，結果第一行會變成兩顆星。

第二種是巢狀迴圈，一格一格判斷。第 i 行有 i 個位置，j 從一跑到 i。如果 j 等於一，代表在左邊；j 等於 i，代表在斜邊；i 等於 n，代表在底邊。在邊上就印星號，不然印空格。這個想法比較通用，空心正方形、空心菱形都是同一招。

我用 n 等於四走一遍分類的版本：i 等於一印一顆；i 等於二，中間零個空格，兩顆；i 等於三，中間一個空格；i 等於四是底邊，四顆。跟圖一樣。

複雜度是 O(n²)，三角形大約有 n 平方除以二格，每一格判斷一次。

---

## 2.8 數字三角形【必考】

<!-- solution: ch02_08_number_triangle -->

> 練習：[`practice/ch02_08_number_triangle.py`](practice/ch02_08_number_triangle.py) · 自我檢查：`python3 scripts/check.py ch02_08`

### 1. 題目

印出 n 行：第 i 行印出 1 到 i 的數字，中間不空格。n = 4 時要印出：

<!-- gen: printed(number_triangle_loop(4)) -->

```text
1
12
123
1234
```

<!-- /gen -->

### 2. 開口先確認

<details>
<summary>要先確認的事</summary>

**容易看錯的地方**

- 第 i 行是「1 到 i」，不是「i 重複 i 次」（`1`、`22`、`333`）。後者是另一題，見追問 1。
- 數字之間有沒有空格？

**該反問的邊界**

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 每一行是 1 到 i，還是 i 重複 i 次，還是連續往下數（1、23、456）？ | 三種都常見 | 1 到 i |
| n 會超過 9 嗎？ | 兩位數會讓形狀歪掉 | 1 ≤ n ≤ 9 |
| 數字之間有空格嗎？ | 換成 `" ".join` | 沒有 |

</details>

### 3. 規律與做法

| 想法 | 怎麼做 |
|---|---|
| 巢狀迴圈 | 跟直角三角形一樣，內層 j 從 1 跑到 i，印 j 而不是印星號 |
| 一層迴圈累加 | 用一個字串 `row` 記住上一行，每行先接上 `str(i)` 再印 |

這題用不上字串乘法：每個位置的數字都不一樣，不是同一個字元重複。字串乘法適合追問 1 的 `1`、`22`、`333`。

### 4. 程式

**解法一：巢狀迴圈**

```python
def number_triangle_loop(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(j, end="")
        print()
```

`print(j, end="")` 可以直接印整數，不用先轉字串。

```python
number_triangle_loop(5)
```

<!-- output -->
```text
1
12
123
1234
12345
```
<!-- /output -->

**解法二：一層迴圈，每行接上一個數字**

```python
def number_triangle_accumulate(n):
    row = ""
    for i in range(1, n + 1):
        row += str(i)
        print(row)
```

`row += str(i)` 一定要先轉成字串：字串不能直接加整數（見常見錯誤 2）。

```python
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

### 5. 複雜度

時間 O(n²)：總共印 1 + 2 + … + n 個數字。空間：巢狀迴圈 O(1)，累加版的 `row` 最長 n 個字元，O(n)。

**一句話怎麼講**：「總共印大約 n 平方除以 2 個數字，O(n²)。」

### 6. 常見錯誤

**錯誤 1：內層印成 `i`**

<details>
<summary>程式和執行結果</summary>

```python
def number_triangle_print_i(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(i, end="")
        print()

number_triangle_print_i(4)
```

<!-- output -->
```text
1
22
333
4444
```
<!-- /output -->

</details>

印出的是「i 重複 i 次」。這也是一種常考的圖形（追問 1），但不是這題。內層要印的是**內層的變數 j**。

**錯誤 2：字串直接加整數**

<details>
<summary>程式和執行結果</summary>

<!-- verify: error TypeError -->

```python
def number_triangle_no_str(n):
    row = ""
    for i in range(1, n + 1):
        row += i
        print(row)

number_triangle_no_str(3)
```

<!-- output -->
```text
TypeError: can only concatenate str (not "int") to str
```
<!-- /output -->

</details>

`print` 會自動把整數轉成文字，但 `+` 不會，字串只能加字串。

### 7. 追問與變化題

**追問 1：第 i 行印 i 個 i（1、22、333）？**

<details>
<summary>答案</summary>

這次每一行是同一個字元重複，可以用字串乘法：

```python
def repeat_triangle(n):
    for i in range(1, n + 1):
        print(str(i) * i)

repeat_triangle(4)
```

<!-- output -->
```text
1
22
333
4444
```
<!-- /output -->

</details>

**追問 2：數字一直往下數（Floyd 三角形：1、2 3、4 5 6）？**

<details>
<summary>答案</summary>

多一個計數器 `num`，在兩層迴圈外面，每印一個就加 1：

```python
def floyd_triangle(n):
    num = 1
    for i in range(1, n + 1):
        row = []
        for j in range(i):
            row.append(str(num))
            num += 1
        print(" ".join(row))

floyd_triangle(4)
```

<!-- output -->
```text
1
2 3
4 5 6
7 8 9 10
```
<!-- /output -->

`num` 一定要放在外層迴圈之前，放在裡面每一行都會從 1 重來。

</details>

**追問 3：n 超過 9 會怎樣？**

<details>
<summary>答案</summary>

兩位數佔兩格，最後幾行會比預期寬，例如 n = 11 的最後一行：

```python
row = ""
for i in range(1, 12):
    row += str(i)
print(row, len(row))
```

<!-- output -->
```text
1234567891011 13
```
<!-- /output -->

11 個數字卻有 13 個字元。如果要對齊，可以讓數字之間用空格隔開，或只印個位數 `i % 10`，先問面試官要哪一種。

</details>

### 8. 邊寫邊講的講稿

我先確認題目：第 i 行印出一到 i 的數字，數字中間不空格，例如第三行是一二三。n 不會超過九，對嗎？因為兩位數會讓形狀歪掉。另外我想確認不是第 i 行印 i 個 i 那種。

我用 n 等於四列出來：一、一二、一二三、一二三四。每一行有 i 個數字，形狀跟直角三角形一樣，差別只在每個位置印的是它在這一行的第幾個。

所以第一種寫法跟直角三角形幾乎一樣：外層 i 從一跑到 n，內層 j 從一跑到 i，每次印 j，不換行，內層跑完再換行。這裡要小心內層印的是 j 不是 i，印成 i 會變成一、二二、三三三。

我還發現每一行其實就是上一行後面多接一個數字，所以第二種寫法只要一層迴圈：用一個字串 row 記住上一行，每一圈接上 i 轉成的字串再印出來。要記得先把 i 轉成字串，因為字串不能直接加整數，會出現 TypeError。

我用 n 等於四走一遍第二種寫法：row 從空字串開始，i 等於一變成一，i 等於二變成一二，再來一二三、一二三四，每一圈都印出來，跟預期一樣。

複雜度是 O(n²)，因為總共印了大約 n 平方除以二個數字。

---

## 2.9 巴斯卡三角形【常考】

<!-- solution: ch02_09_pascal_triangle -->

> 練習：[`practice/ch02_09_pascal_triangle.py`](practice/ch02_09_pascal_triangle.py) · 自我檢查：`python3 scripts/check.py ch02_09`

### 1. 題目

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

### 2. 開口先確認

<details>
<summary>要先確認的事</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 要回傳數字（list），還是印出圖形？ | LeetCode 版回傳 list，面試現場常要印出來 | 兩個都寫：先算數字，再印 |
| n = 1 是只有 `[1]` 嗎？ | 確認從哪一行算起 | 是 |
| 要印到第幾行？ | 第 6 行出現 10（兩位數），置中會歪 | 印的版本假設 n ≤ 5 |

</details>

### 3. 規律與做法

**算數字**：先放一個全部是 1、長度 i + 1 的 list（i 從 0 算），再用上一行把中間填好：`row[j] = rows[i - 1][j - 1] + rows[i - 1][j]`，j 從 1 跑到 i - 1。

**印出來**：跟金字塔一樣的推導。第 i 行（從 1 算）有 i 個數字、i - 1 個隔開的空格，寬度是 2i - 1，和金字塔第 i 行的星號一樣寬，所以前面一樣是 **n - i 個空格**。

### 4. 程式

**解法一：由上一行推出下一行**

```python
def pascal_rows(n):
    rows = []
    for i in range(n):
        row = [1] * (i + 1)
        for j in range(1, i):
            row[j] = rows[i - 1][j - 1] + rows[i - 1][j]
        rows.append(row)
    return rows
```

- i = 0、1 時內層的 `range(1, i)` 是空的，所以這兩行就是全部 1。
- 每一行都是**新的** list（`[1] * (i + 1)`），不會改到上一行。

**用內建：組合數**

第 i 行第 j 個剛好是「i 取 j」的組合數，`math.comb(i, j)` 直接算：

```python
import math


def pascal_rows_comb(n):
    return [[math.comb(i, j) for j in range(i + 1)] for i in range(n)]
```

**印出置中的三角形**

```python
def print_pascal(n):
    rows = pascal_rows(n)
    for i in range(1, n + 1):
        print(" " * (n - i) + " ".join(str(x) for x in rows[i - 1]))
```

```python
print(pascal_rows(5) == pascal_rows_comb(5))
print_pascal(4)
```

<!-- output -->
```text
True
   1
  1 1
 1 2 1
1 3 3 1
```
<!-- /output -->

### 5. 複雜度

時間 O(n²)：總共 1 + 2 + … + n 個數字，每個 O(1) 算出來。空間 O(n²)（要存全部的行）。

**一句話怎麼講**：「總共大約 n 平方除以 2 個數字，每個都是上一行兩個數字相加，時間和空間都是 O(n²)。」

### 6. 常見錯誤

**錯誤 1：重複使用同一個 list**

<details>
<summary>程式和執行結果</summary>

```python
def pascal_shared_row(n):
    rows = []
    row = []
    for i in range(n):
        row.append(1)
        for j in range(i - 1, 0, -1):
            row[j] = row[j] + row[j - 1]
        rows.append(row)
    return rows

print(pascal_shared_row(4))
```

<!-- output -->
```text
[[1, 3, 3, 1], [1, 3, 3, 1], [1, 3, 3, 1], [1, 3, 3, 1]]
```
<!-- /output -->

</details>

每一行的數字其實算對了，但 `rows` 裡放的四個都是**同一個 list 物件**，最後一次修改讓每一行都變成最後一行的樣子。要放進去時用 `rows.append(row[:])` 複製一份，或每一行都建新的 list。

**錯誤 2：內層 range 跑到 i，超出上一行的長度**

<details>
<summary>程式和執行結果</summary>

<!-- verify: error IndexError -->

```python
def pascal_index_error(n):
    rows = []
    for i in range(n):
        row = [1] * (i + 1)
        for j in range(1, i + 1):
            row[j] = rows[i - 1][j - 1] + rows[i - 1][j]
        rows.append(row)
    return rows

print(pascal_index_error(3))
```

<!-- output -->
```text
IndexError: list index out of range
```
<!-- /output -->

</details>

上一行只有 i 個數字（index 0 到 i - 1），`rows[i - 1][i]` 越界。最後一個 1 是頭尾，不用算，所以 j 只跑到 i - 1。

### 7. 追問與變化題

**追問 1：只要第 n 行，不要存整個三角形？**

<details>
<summary>答案</summary>

只留「上一行」，每次用它算出新的一行：

```python
def pascal_row_only(n):
    row = [1]
    for _ in range(n - 1):
        row = [1] + [row[j] + row[j + 1] for j in range(len(row) - 1)] + [1]
    return row

print(pascal_row_only(1), pascal_row_only(5), pascal_row_only(7))
```

<!-- output -->
```text
[1] [1, 4, 6, 4, 1] [1, 6, 15, 20, 15, 6, 1]
```
<!-- /output -->

空間從 O(n²) 降到 O(n)。

</details>

**追問 2：印到第 6 行會怎樣？**

<details>
<summary>答案</summary>

```python
print_pascal(6)
```

<!-- output -->
```text
     1
    1 1
   1 2 1
  1 3 3 1
 1 4 6 4 1
1 5 10 10 5 1
```
<!-- /output -->

第 6 行有 10，佔兩格，最後一行比上面寬了一格，就歪了。要排整齊，每個數字要用固定寬度印（例如 `f"{x:3d}"`），前面的空格也要跟著調整。面試時能指出「兩位數會歪」就夠了。

</details>

### 8. 開場三句

我先確認題目是要回傳前 n 行的數字，還是要印出置中的三角形，如果兩個都要，我會先把數字算好再處理印的部分。我先手算前五行，發現每行頭尾都是一，中間每個數字是上一行左上加右上，所以每一行可以用上一行推出來。我的做法是每行先建一個全部是一的新 list，再用上一行把中間填好，印的時候前面的空格跟金字塔一樣是 n 減 i 個。

---

## 2.10 正方形與空心正方形【必考】

<!-- solution: ch02_10_square -->

> 練習：[`practice/ch02_10_square.py`](practice/ch02_10_square.py) · 自我檢查：`python3 scripts/check.py ch02_10`

### 1. 題目

`square(n)` 印出 n × n 的實心正方形；`hollow_square(n)` 只印外框。n = 4 時：

<!-- gen: printed(square_mul(4)) -->

```text
****
****
****
****
```

<!-- /gen -->

<!-- gen: printed(hollow_square_mul(4)) -->

```text
****
*  *
*  *
****
```

<!-- /gen -->

### 2. 開口先確認

<details>
<summary>要先確認的事</summary>

**容易看錯的地方**

- 文字的字元高度大約是寬度的兩倍，所以 4 × 4 的星號看起來是**直的長方形**。這是正常的；如果面試官想要看起來方的，就在星號之間加空格（追問 1）。

**該反問的邊界**

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| n = 1、2 時空心長怎樣？ | 太小沒有洞 | n = 1 一顆星；n = 2 是 2 × 2 實心 |
| 星號之間要空格嗎？ | 寬度變 2n - 1 | 不用 |
| 寬高會不同嗎（長方形）？ | 參數要分開 | 正方形，見追問 2 |

</details>

### 3. 規律與做法

| 寫法 | 實心 | 空心 |
|---|---|---|
| 巢狀迴圈 | 兩層都跑 n 次，每格印星號 | 每一格判斷**在不在邊上**：`i == 1 or i == n or j == 1 or j == n` |
| 字串乘法 | 每行印 `"*" * n` | 第 1 行、第 n 行印 `"*" * n`，其他行印 `"*" + " " * (n - 2) + "*"` |

「判斷在不在邊上」跟 [2.7 空心三角形](#27-空心直角三角形必考) 是同一招，只是正方形有四條邊。

### 4. 程式

**實心，解法一：巢狀迴圈**

```python
def square_loop(n):
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            print("*", end="")
        print()
```

**實心，解法二：字串乘法**

```python
def square_mul(n):
    for i in range(1, n + 1):
        print("*" * n)
```

**空心，解法一：巢狀迴圈**

```python
def hollow_square_loop(n):
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if i == 1 or i == n or j == 1 or j == n:
                print("*", end="")
            else:
                print(" ", end="")
        print()
```

**空心，解法二：字串乘法**

```python
def hollow_square_mul(n):
    for i in range(1, n + 1):
        if i == 1 or i == n:
            print("*" * n)
        else:
            print("*" + " " * (n - 2) + "*")
```

```python
square_loop(4)
print("---")
hollow_square_loop(5)
print("---")
hollow_square_mul(4)
```

<!-- output -->
```text
****
****
****
****
---
*****
*   *
*   *
*   *
*****
---
****
*  *
*  *
****
```
<!-- /output -->

### 5. 複雜度

時間 O(n²)（n × n 格），空間 O(1) 或 O(n)。

**一句話怎麼講**：「n 乘 n 格，每格處理一次，O(n²)。」

### 6. 常見錯誤

**錯誤 1：只處理第一行，忘了最後一行**

<details>
<summary>程式和執行結果</summary>

```python
def hollow_square_no_bottom(n):
    for i in range(1, n + 1):
        if i == 1:
            print("*" * n)
        else:
            print("*" + " " * (n - 2) + "*")

hollow_square_no_bottom(4)
```

<!-- output -->
```text
****
*  *
*  *
*  *
```
<!-- /output -->

</details>

**錯誤 2：條件用 `and` 而不是 `or`**

<details>
<summary>程式和執行結果</summary>

```python
def hollow_square_and(n):
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if (i == 1 or i == n) and (j == 1 or j == n):
                print("*", end="")
            else:
                print(" ", end="")
        print()

hollow_square_and(4)
```

<!-- output -->
```text
*  *


*  *
```
<!-- /output -->

</details>

`and` 要「行在邊上**而且**列在邊上」，只剩四個角。在任何一條邊上就要印，所以是 `or`。

### 7. 追問與變化題

**追問 1：星號之間加空格，讓它看起來比較方？**

<details>
<summary>答案</summary>

每一行先做出 n 個字元的 list（星號或空格），再用 `" ".join` 接起來：

```python
def hollow_square_spaced(n):
    for i in range(1, n + 1):
        cells = []
        for j in range(1, n + 1):
            if i == 1 or i == n or j == 1 or j == n:
                cells.append("*")
            else:
                cells.append(" ")
        print(" ".join(cells).rstrip())

hollow_square_spaced(4)
```

<!-- output -->
```text
* * * *
*     *
*     *
* * * *
```
<!-- /output -->

中間行的空格格子 join 之後尾巴不會有空格（最後一格是星號），但保險起見加 `rstrip()`。

</details>

**追問 2：長方形，寬 w、高 h？**

<details>
<summary>答案</summary>

把 n 拆成兩個參數，行數用 h、每行寬度用 w：

```python
def hollow_rectangle(w, h):
    for i in range(1, h + 1):
        if i == 1 or i == h:
            print("*" * w)
        else:
            print("*" + " " * (w - 2) + "*")

hollow_rectangle(6, 3)
```

<!-- output -->
```text
******
*    *
******
```
<!-- /output -->

</details>

**追問 3：棋盤格（星號和空格交錯）？**

<details>
<summary>答案</summary>

判斷條件換成 `(i + j) % 2 == 0`：行和列的和是偶數就印星號。

```python
def checkerboard(n):
    for i in range(1, n + 1):
        row = ""
        for j in range(1, n + 1):
            if (i + j) % 2 == 0:
                row += "*"
            else:
                row += " "
        print(row.rstrip())

checkerboard(4)
```

<!-- output -->
```text
* *
 * *
* *
 * *
```
<!-- /output -->

「每一格判斷要印什麼」這個框架，換條件就能畫出各種圖形。

</details>

### 8. 邊寫邊講的講稿

我先確認題目：實心的是 n 乘 n 的星號；空心的只印外框，裡面是空格。星號之間不用空格，行尾也不補空格，對嗎？n 等於一的時候是一顆星，n 等於二的時候外框就是全部，會是實心的。

實心的很直接，每一行都印 n 顆星，印 n 行。巢狀迴圈就是兩層都跑 n 次；字串乘法就是每行印星號乘以 n。

空心的我用 n 等於五列表：第一行和最後一行是五顆全滿；中間三行都是頭尾一顆星，中間三個空格，也就是 n 減二個。

我先寫巢狀迴圈的版本，用一格一格判斷的方式。i 是第幾行，j 是第幾列，都從一跑到 n。如果 i 等於一或 i 等於 n，代表在上下兩條邊；如果 j 等於一或 j 等於 n，代表在左右兩條邊。四個條件用 or 接起來，只要在任何一條邊上就印星號，不然印空格。這裡要用 or 不能用 and，用 and 的話只會剩下四個角。

字串乘法的版本是一行一行分類：第一行和最後一行印 n 顆，其他行印一顆星、n 減二個空格、再一顆星。

我用 n 等於四走一遍字串乘法的版本：i 等於一，四顆；i 等於二和三，星號、兩個空格、星號；i 等於四，四顆。對。n 等於二的時候第一行和最後一行就是全部，會印兩行兩顆星，也對。

複雜度是 O(n²)，因為總共有 n 乘 n 格。

---

## 2.11 九九乘法表【必考】

<!-- solution: ch02_11_multiplication_table -->

> 練習：[`practice/ch02_11_multiplication_table.py`](practice/ch02_11_multiplication_table.py) · 自我檢查：`python3 scripts/check.py ch02_11`

### 1. 題目

印出下三角形的乘法表：第 i 行印出 1×i 到 i×i，項目之間用一個空格隔開，行尾不要有空格。n 預設是 9。n = 4 時要印出：

<!-- gen: printed(multiplication_table_join(4)) -->

```text
1x1=1
1x2=2 2x2=4
1x3=3 2x3=6 3x3=9
1x4=4 2x4=8 3x4=12 4x4=16
```

<!-- /gen -->

### 2. 開口先確認

<details>
<summary>要先確認的事</summary>

**容易看錯的地方**

- 是「下三角形」（第 i 行有 i 項）還是完整的 9 × 9？兩種都常見。
- 每一項的格式：`1x2=2`、`1*2=2`、`2x1=2`？先跟面試官對好，或直接說你打算用的格式。

**該反問的邊界**

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 下三角還是完整的表？ | 內層迴圈的範圍不同 | 下三角 |
| 需要對齊嗎？ | 兩位數會讓欄位對不齊（追問 2） | 不用 |
| 只做 9 × 9，還是 n 可以變？ | 寫成參數比較好測 | `n=9` 當預設值 |

</details>

### 3. 規律與做法

外層 i 從 1 到 n（第幾行），內層 j 從 1 到 i（這一行的第幾項）。難的只有「空格放哪裡」：

| 寫法 | 怎麼處理空格 |
|---|---|
| 巢狀迴圈 + `end` | 不是最後一項就 `end=" "`，最後一項正常換行 |
| 先組 list 再 `join` | 把這一行的項目放進 list，`" ".join(row)` 只會在項目「之間」放空格 |

`join` 的寫法不用判斷「是不是最後一項」，比較不會錯。

### 4. 程式

**解法一：巢狀迴圈，用 `end` 控制空格和換行**

```python
def multiplication_table_loop(n=9):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            if j < i:
                print(f"{j}x{i}={j * i}", end=" ")
            else:
                print(f"{j}x{i}={j * i}")
```

`f"{j}x{i}={j * i}"` 是 f-string：大括號裡的運算式會被換成它的值。

**解法二：每行先組成 list，再 `join`**

```python
def multiplication_table_join(n=9):
    for i in range(1, n + 1):
        row = []
        for j in range(1, i + 1):
            row.append(f"{j}x{i}={j * i}")
        print(" ".join(row))
```

```python
multiplication_table_loop()
```

<!-- output -->
```text
1x1=1
1x2=2 2x2=4
1x3=3 2x3=6 3x3=9
1x4=4 2x4=8 3x4=12 4x4=16
1x5=5 2x5=10 3x5=15 4x5=20 5x5=25
1x6=6 2x6=12 3x6=18 4x6=24 5x6=30 6x6=36
1x7=7 2x7=14 3x7=21 4x7=28 5x7=35 6x7=42 7x7=49
1x8=8 2x8=16 3x8=24 4x8=32 5x8=40 6x8=48 7x8=56 8x8=64
1x9=9 2x9=18 3x9=27 4x9=36 5x9=45 6x9=54 7x9=63 8x9=72 9x9=81
```
<!-- /output -->

### 5. 複雜度

時間 O(n²)：總共 1 + 2 + … + n 項。九九乘法表的 n 固定是 9，所以實際上是常數時間，但面試時講成「對 n 是 O(n²)」。

**一句話怎麼講**：「第 i 行有 i 項，總共大約 n 平方除以 2 項，O(n²)。」

### 6. 常見錯誤

**錯誤 1：每一項後面都印空格**

<details>
<summary>程式和執行結果</summary>

```python
def multiplication_table_trailing(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(f"{j}x{i}={j * i}", end=" ")
        print()

import io
import contextlib

buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    multiplication_table_trailing(3)
for line in buf.getvalue().splitlines():
    print(repr(line))
```

<!-- output -->
```text
'1x1=1 '
'1x2=2 2x2=4 '
'1x3=3 2x3=6 3x3=9 '
```
<!-- /output -->

</details>

（下半段只是把印出來的東西抓下來、用 `repr` 顯示，好讓你看到行尾的空格。）每一行尾巴都多一個空格，肉眼看不出來，逐字比對的測試會判錯。

**錯誤 2：內層寫成 `range(1, i)`**

<details>
<summary>程式和執行結果</summary>

```python
def multiplication_table_short(n):
    for i in range(1, n + 1):
        row = []
        for j in range(1, i):
            row.append(f"{j}x{i}={j * i}")
        print(" ".join(row))

multiplication_table_short(4)
```

<!-- output -->
```text

1x2=2
1x3=3 2x3=6
1x4=4 2x4=8 3x4=12
```
<!-- /output -->

</details>

每一行都少了最後一項（i × i），第一行整個是空的。

**錯誤 3：用逗號隔開，被自動加了空格**

<details>
<summary>程式和執行結果</summary>

```python
def multiplication_table_commas(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(j, "x", i, "=", j * i, end=" ")
        print()

multiplication_table_commas(2)
```

<!-- output -->
```text
1 x 1 = 1
1 x 2 = 2 2 x 2 = 4
```
<!-- /output -->

</details>

`print` 的每個參數之間都會插入一個空格，格式就散掉了。要組合成一個字串時，用 f-string。

### 7. 追問與變化題

**追問 1：印完整的 9 × 9（長方形）？**

<details>
<summary>答案</summary>

內層改成固定跑到 n：

```python
def multiplication_table_full(n=9):
    for i in range(1, n + 1):
        row = []
        for j in range(1, n + 1):
            row.append(f"{j}x{i}={j * i}")
        print(" ".join(row))

multiplication_table_full(3)
```

<!-- output -->
```text
1x1=1 2x1=2 3x1=3
1x2=2 2x2=4 3x2=6
1x3=3 2x3=6 3x3=9
```
<!-- /output -->

</details>

**追問 2：讓每一欄對齊？**

<details>
<summary>答案</summary>

把乘積固定印成 2 格寬：`f"{j * i:2d}"` 會在一位數前面補一個空格。

```python
def multiplication_table_aligned(n=9):
    for i in range(1, n + 1):
        row = []
        for j in range(1, i + 1):
            row.append(f"{j}x{i}={j * i:2d}")
        print(" ".join(row))

multiplication_table_aligned(5)
```

<!-- output -->
```text
1x1= 1
1x2= 2 2x2= 4
1x3= 3 2x3= 6 3x3= 9
1x4= 4 2x4= 8 3x4=12 4x4=16
1x5= 5 2x5=10 3x5=15 4x5=20 5x5=25
```
<!-- /output -->

`:2d` 是格式指定：整數（d）、最少 2 格寬、靠右。

</details>

### 8. 邊寫邊講的講稿

我先確認題目：要印的是下三角形的九九乘法表，第 i 行是一乘 i 一直到 i 乘 i，每一項的格式像一 x 二等於二，項目之間空一格，行尾不要有空格，對嗎？我會把 n 寫成參數，預設是九，這樣比較好測。

我先列前四行：第一行一項，第二行兩項，第三行三項，第四行四項，形狀跟直角三角形一樣。第 i 行的第 j 項就是 j 乘 i，j 從一跑到 i。

所以外層 i 從一跑到 n，內層 j 從一跑到 i。比較麻煩的是空格：項目之間要空格，但最後一項後面不能有。我的做法是每一行先把所有項目放進一個 list，最後用空白 join 起來，join 只會在項目之間放空格，就不用判斷是不是最後一項。每一項用 f-string 組成 j x i 等於 j 乘 i 的字串。

如果要用 print 的 end 參數，也可以：不是最後一項就 end 給空格，最後一項就正常換行。但這個寫法要多一個判斷，比較容易漏。另外不能用 print 的逗號把數字和符號分開，因為 print 會在每個參數之間自動加空格。

我用 n 等於三走一遍：i 等於一，row 只有一 x 一等於一；i 等於二，row 有兩項，用空白接起來；i 等於三，三項。印出來三行，行尾沒有空格，對。

複雜度是 O(n²)，總共大約 n 平方除以二項；九九乘法表的 n 固定是九，所以實際上是常數時間。
