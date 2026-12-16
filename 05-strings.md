# 第 5 章 字串題【常考】

> **一句話重點**：Python 的字串**不能改**，要改就先轉成 list，改完再 `"".join()`；在迴圈裡一直用 `+=` 接字串，每次都會產生新字串。字串題大多靠三招：**切片 `[::-1]`**、**左右雙指標**、**用 dict 計數**。

字串題的難度通常不在演算法，而在**邊界**：大小寫算不算一樣？空白、標點要不要管？空字串回傳什麼？能不能用 `[::-1]`、`split()`、`Counter` 這些內建工具？開口先把這幾件事問清楚，題目就成功一半。

| # | 題目 | 優先級 | 一句話 |
|---|---|---|---|
| 5.1 | [反轉字串](#51-反轉字串常考) | 【常考】 | 內建用 `s[::-1]`；不用內建就轉 list、左右指標交換、再 `join` |
| 5.2 | [判斷回文](#52-判斷回文常考) | 【常考】 | 左右指標往中間比，一有不同就回傳 False；先問大小寫和標點算不算 |
| 5.3 | [統計每個字元出現次數](#53-統計每個字元出現次數常考) | 【常考】 | `counts[ch] = counts.get(ch, 0) + 1`；內建用 `Counter` |
| 5.4 | [判斷兩個字串是否為相同字母重排](#54-判斷兩個字串是否為相同字母重排常考) | 【常考】 | 排序後相等（O(n log n)），或計數後相等（O(n)）；不能只比 set |
| 5.5 | [找第一個不重複的字元](#55-找第一個不重複的字元常考) | 【常考】 | 第一遍計數、第二遍**照原字串順序**找次數是 1 的 |
| 5.6 | [計算母音個數](#56-計算母音個數常考) | 【常考】 | `ch in "aeiouAEIOU"`；不要寫成 `ch == "a" or "e"` |
| 5.7 | [反轉句子裡的單字順序](#57-反轉句子裡的單字順序常考) | 【常考】 | `" ".join(s.split()[::-1])`；`split()` 不給參數才會吃掉多餘空白 |
| 5.8 | [字串壓縮](#58-字串壓縮加分) | 【加分】 | 數「連續」的同一個字元；迴圈結束後別忘了最後一段 |

這章用到的手法（雙指標、dict 計數）在[第 8 章](08-techniques.md)有整理。

---

## 字串題共用的觀念

**1. 字串可以讀、可以切，但不能改**

```python
s = "cat"
print(s[0], s[-1], len(s), s[1:], s[::-1])
```

<!-- output -->
```text
c t 3 at tac
```
<!-- /output -->

<!-- verify: error TypeError -->

```python
s = "cat"
s[0] = "b"
```

<!-- output -->
```text
TypeError: 'str' object does not support item assignment
```
<!-- /output -->

要改某個字元，先轉成 list，改完再接回字串：

```python
chars = list("cat")
chars[0] = "b"
print(chars, "".join(chars))
```

<!-- output -->
```text
['b', 'a', 't'] bat
```
<!-- /output -->

**2. 用 `+=` 接字串 vs 放進 list 最後 `join`**

字串不能改，所以 `result += ch` 其實是「建立一個新字串，把舊的內容和 `ch` 複製進去」。長度 n 的字串接 n 次，最壞要複製 1 + 2 + … + n 個字元，是 O(n²)。（CPython 有時會偷偷優化成原地接上去，但不保證，面試時不要依賴。）

比較穩的寫法是先 `append` 到 list（每次 O(1)），最後 `"".join(list)` 一次接起來（O(n)）。面試時寫 `+=` 沒關係，但要能講出這個差別。

**3. 開口先問的四件事**

| 問什麼 | 例子 |
|---|---|
| 大小寫算一樣嗎？ | `"Aba"` 算不算回文？ |
| 空白、標點要不要管？ | `"race car"`、`"A man, a plan..."` |
| 空字串回傳什麼？ | 回文回傳 True？找不到字元回傳 None 還是 -1？ |
| 可以用內建嗎？ | `[::-1]`、`reversed()`、`split()`、`sorted()`、`Counter` |

---

## 5.1 反轉字串【常考】

<!-- solution: ch05_01_reverse_string -->

> 練習：[`practice/ch05_01_reverse_string.py`](practice/ch05_01_reverse_string.py) · 自我檢查：`python3 scripts/check.py ch05_01`

### 1. 題目

回傳把字串 `s` 前後反過來的新字串。

| 輸入 | 輸出 |
|---|---|
| `"hello"` | `"olleh"` |
| `"ab"` | `"ba"` |
| `"a"` | `"a"` |
| `""` | `""` |

### 2. 開口先確認

**容易看錯的地方**

- 這題是**回傳新字串**。LeetCode 344 給的是字元的 list，要**原地**反轉、不回傳東西，寫法不同（見追問 1）。
- 反轉的是整串字元，不是單字順序（單字順序是 [5.7](#57-反轉句子裡的單字順序常考)）。

**該反問的邊界**

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 可以用 `s[::-1]` 或 `reversed()` 嗎？ | 可以的話一行結束；通常會被要求自己寫 | 兩種都寫 |
| 給的是字串還是字元 list？要原地改嗎？ | 字串不能原地改 | 字串，回傳新的 |
| 空字串、一個字元？ | 迴圈要能跑 0 次 | 原樣回傳 |

### 3. 小數字手算

幾個例子，看反轉後每個字元跑到哪裡：

<!-- gen: table((["s", "反轉後", "頭尾成對交換"], [[repr(t), repr(reverse_builtin(t)), "、".join(f"{t[k]}↔{t[len(t) - 1 - k]}" for k in range(len(t) // 2)) or "不用換"] for t in ["hello", "abcd", "a", ""]])) -->

| s | 反轉後 | 頭尾成對交換 |
|---|---|---|
| 'hello' | 'olleh' | h↔o、e↔l |
| 'abcd' | 'dcba' | a↔d、b↔c |
| 'a' | 'a' | 不用換 |
| '' | '' | 不用換 |

<!-- /gen -->

- 反轉後的第 k 個字元，是原本**倒數**第 k 個，所以可以從最後一個往前，一個一個接起來。
- 也可以**頭尾成對交換**：長度 n 只要換 n // 2 次。奇數長度（`"hello"`）正中間的 `"l"` 不用動；偶數長度（`"abcd"`）剛好兩兩成對。
- 一個字元和空字串反轉後不變，不用特別處理，但寫完要拿來試。

### 4. 規律與做法

- 長度 n 的字串，反轉後的第 k 個字元是原本的第 `n - 1 - k` 個。
- **從後往前接**：`i` 從 `n - 1` 走到 `0`，依序接上 `s[i]`。`range(n - 1, -1, -1)` 的結尾寫 `-1` 才會包含 0。
- **左右指標交換**：`left` 從頭、`right` 從尾，交換後往中間走，`left < right` 時才繼續。字串不能改，所以先轉 list，最後 `"".join()`。

### 5. 程式

**用內建**（面試官沒禁止時）

```python
def reverse_builtin(s):
    return s[::-1]
```

**解法一：從後往前接**（最直覺）

```python
def reverse_loop(s):
    result = ""
    for i in range(len(s) - 1, -1, -1):
        result += s[i]
    return result
```

**解法二：左右指標交換**（不用內建、也不靠 `+=`）

```python
def reverse_two_pointers(s):
    chars = list(s)
    left, right = 0, len(chars) - 1
    while left < right:
        chars[left], chars[right] = chars[right], chars[left]
        left += 1
        right -= 1
    return "".join(chars)
```

- `chars[left], chars[right] = chars[right], chars[left]`：右邊先算完再同時指定，一行就完成交換，不需要暫存變數。
- 只走一半（`left < right`），每個位置只被換一次。

```python
for s in ["hello", "ab", "a", ""]:
    print(repr(s), repr(reverse_builtin(s)), repr(reverse_loop(s)), repr(reverse_two_pointers(s)))
```

<!-- output -->
```text
'hello' 'olleh' 'olleh' 'olleh'
'ab' 'ba' 'ba' 'ba'
'a' 'a' 'a' 'a'
'' '' '' ''
```
<!-- /output -->

### 6. 逐行追蹤

`reverse_loop("abc")`：

<!-- gen: trace(reverse_loop("abc"), show=["i", "s[i]", "result"]) -->

| 步驟 | 行 | 這一行 | 結果 | i | s[i] | result |
|---|---|---|---|---|---|---|
| 1 | 2 | `result = ""` |  |  |  | '' |
| 2 | 3 | `for i in range(len(s) - 1, -1, -1):` |  | 2 | 'c' | '' |
| 3 | 4 | `result += s[i]` |  | 2 | 'c' | 'c' |
| 4 | 3 | `for i in range(len(s) - 1, -1, -1):` |  | 1 | 'b' | 'c' |
| 5 | 4 | `result += s[i]` |  | 1 | 'b' | 'cb' |
| 6 | 3 | `for i in range(len(s) - 1, -1, -1):` |  | 0 | 'a' | 'cb' |
| 7 | 4 | `result += s[i]` |  | 0 | 'a' | 'cba' |
| 8 | 3 | `for i in range(len(s) - 1, -1, -1):` | 迴圈結束 | 0 | 'a' | 'cba' |
| 9 | 5 | `return result` | 'cba' | 0 | 'a' | 'cba' |

<!-- /gen -->

`reverse_two_pointers("hello")`：

<!-- gen: trace(reverse_two_pointers("hello"), show=["left", "right", "chars"]) -->

| 步驟 | 行 | 這一行 | 結果 | left | right | chars |
|---|---|---|---|---|---|---|
| 1 | 2 | `chars = list(s)` |  |  |  | ['h', 'e', 'l', 'l', 'o'] |
| 2 | 3 | `left, right = 0, len(chars) - 1` |  | 0 | 4 | ['h', 'e', 'l', 'l', 'o'] |
| 3 | 4 | `while left < right:` | True | 0 | 4 | ['h', 'e', 'l', 'l', 'o'] |
| 4 | 5 | `chars[left], chars[right] = chars[right], chars[left]` |  | 0 | 4 | ['o', 'e', 'l', 'l', 'h'] |
| 5 | 6 | `left += 1` |  | 1 | 4 | ['o', 'e', 'l', 'l', 'h'] |
| 6 | 7 | `right -= 1` |  | 1 | 3 | ['o', 'e', 'l', 'l', 'h'] |
| 7 | 4 | `while left < right:` | True | 1 | 3 | ['o', 'e', 'l', 'l', 'h'] |
| 8 | 5 | `chars[left], chars[right] = chars[right], chars[left]` |  | 1 | 3 | ['o', 'l', 'l', 'e', 'h'] |
| 9 | 6 | `left += 1` |  | 2 | 3 | ['o', 'l', 'l', 'e', 'h'] |
| 10 | 7 | `right -= 1` |  | 2 | 2 | ['o', 'l', 'l', 'e', 'h'] |
| 11 | 4 | `while left < right:` | False | 2 | 2 | ['o', 'l', 'l', 'e', 'h'] |
| 12 | 8 | `return "".join(chars)` | 'olleh' | 2 | 2 | ['o', 'l', 'l', 'e', 'h'] |

<!-- /gen -->

`left = 2`、`right = 2` 時 `left < right` 是 False，中間的 `"l"` 不用換。

### 7. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| `s[::-1]` | O(n) | O(n)（新字串） |
| 從後往前接 | O(n) 次迴圈，但每次 `+=` 可能複製整串，最壞 O(n²) | O(n) |
| 左右指標 | O(n)（只走一半，每次交換 O(1)） | O(n)（list，因為字串不能原地改） |

**一句話怎麼講**：「每個字元處理一次，時間 O(n)；Python 字串不能改，所以一定要 O(n) 的空間放新的結果。用 += 接字串最壞會變 O(n²)，所以我用 list 交換再 join。」

### 8. 常見錯誤

**錯誤 1：`range` 的結尾寫成 0**

```python
def reverse_range_wrong(s):
    result = ""
    for i in range(len(s) - 1, 0, -1):
        result += s[i]
    return result

print(reverse_range_wrong("hello"), reverse_loop("hello"))
```

<!-- output -->
```text
olle olleh
```
<!-- /output -->

`range` 含頭不含尾，結尾寫 0 就不會跑到索引 0，少了第一個字元。倒著數到 0 要寫 `-1`。

**錯誤 2：起點寫成 `len(s)`**

<!-- verify: error IndexError -->

```python
def reverse_start_wrong(s):
    result = ""
    for i in range(len(s), -1, -1):
        result += s[i]
    return result

print(reverse_start_wrong("hello"))
```

<!-- output -->
```text
IndexError: string index out of range
```
<!-- /output -->

最後一個字元的索引是 `len(s) - 1`。

**錯誤 3：直接在字串上交換**

<!-- verify: error TypeError -->

```python
def reverse_swap_str(s):
    left, right = 0, len(s) - 1
    while left < right:
        s[left], s[right] = s[right], s[left]
        left += 1
        right -= 1
    return s

print(reverse_swap_str("hello"))
```

<!-- output -->
```text
TypeError: 'str' object does not support item assignment
```
<!-- /output -->

字串不能改，要先 `list(s)`。

### 9. 追問與變化題

**追問 1：給的是字元 list，要原地反轉、不回傳（LeetCode 344）？**

<details>
<summary>答案</summary>

拿掉 `list(s)` 和 `join`，直接在傳進來的 list 上交換。函式回傳 `None`，改動會反映在呼叫者的 list 上：

```python
def reverse_in_place(chars):
    left, right = 0, len(chars) - 1
    while left < right:
        chars[left], chars[right] = chars[right], chars[left]
        left += 1
        right -= 1

letters = ["h", "e", "l", "l", "o"]
print(reverse_in_place(letters))
print(letters)
```

<!-- output -->
```text
None
['o', 'l', 'l', 'e', 'h']
```
<!-- /output -->

這時額外空間是 O(1)。

</details>

**追問 2：還有哪些內建寫法？**

<details>
<summary>答案</summary>

`reversed()` 回傳一個倒著走的 iterator，要用 `join` 接回字串：

```python
s = "hello"
print("".join(reversed(s)), s[::-1])
print(reversed(s) == s[::-1])
```

<!-- output -->
```text
olleh olleh
False
```
<!-- /output -->

`reversed(s)` 本身不是字串，直接拿去比較會是 False。

</details>

**追問 3：可以用遞迴寫嗎？**

<details>
<summary>答案</summary>

反轉 = 最後一個字元 + 反轉剩下的部分；空字串是終止條件：

```python
def reverse_recursive(s):
    if s == "":
        return ""
    return s[-1] + reverse_recursive(s[:-1])

print(reverse_recursive("hello"))
```

<!-- output -->
```text
olleh
```
<!-- /output -->

可以寫，但每一層的 `s[:-1]` 都會複製字串（O(n²)），長度超過一千左右還會超過遞迴深度上限。面試時當作展示遞迴觀念就好，主解法用迴圈。

</details>

### 10. 開場三句

我先確認一下，是回傳一個新的反轉字串就好，可以用切片嗎，還是要我自己用迴圈做？如果可以用內建，我會直接用 step 是負一的切片，一行就完成，時間 O(n)。如果不行，我會把字串轉成 list，用左右兩個指標往中間交換，最後再接回字串，因為 Python 的字串不能直接改，一直用加號接字串又可能每次都複製整串。

---

## 5.2 判斷回文【常考】

<!-- solution: ch05_02_palindrome -->

> 練習：[`practice/ch05_02_palindrome.py`](practice/ch05_02_palindrome.py) · 自我檢查：`python3 scripts/check.py ch05_02`

### 1. 題目

判斷字串 `s` 正著讀和反著讀是不是完全一樣（大小寫、空白、標點都要一樣）。

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `"racecar"` | `True` | |
| `"abba"` | `True` | 偶數長度 |
| `"abc"` | `False` | |
| `"Aba"` | `False` | 大小寫不同 |
| `""` | `True` | 空字串反過來還是空字串 |

### 2. 開口先確認

**容易看錯的地方**

- 很多題目（例如 LeetCode 125）其實是「**忽略大小寫、只看英文字母和數字**」，跟這題的「完全比對」不一樣，一定要先問（見追問 1）。
- 回傳的是 True / False，不是印出來。

**該反問的邊界**

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 大小寫算一樣嗎？ | `"Aba"` 的答案會不同 | 不一樣 |
| 空白、標點要跳過嗎？ | `"race car"` 的答案會不同 | 不跳過 |
| 空字串算回文嗎？ | 迴圈一次都不會跑 | 算（回傳 True） |
| 可以用 `s[::-1]` 嗎？ | 會被要求不用額外空間 | 兩種都寫 |

### 3. 小數字手算

從兩端往中間，成對比較：

<!-- gen: table((["s", "頭尾配對（由外往內）", "回文嗎"], [[repr(t), "、".join(f"{t[k]}-{t[len(t) - 1 - k]}" for k in range(len(t) // 2)) or "（沒有要比的）", is_palindrome_builtin(t)] for t in ["racecar", "abba", "abca", "Aba", "a", ""]])) -->

| s | 頭尾配對（由外往內） | 回文嗎 |
|---|---|---|
| 'racecar' | r-r、a-a、c-c | True |
| 'abba' | a-a、b-b | True |
| 'abca' | a-a、b-c | False |
| 'Aba' | A-a | False |
| 'a' | （沒有要比的） | True |
| '' | （沒有要比的） | True |

<!-- /gen -->

- 每一組都一樣才是回文；**只要有一組不一樣就可以停**，例如 `"abca"` 的第二組 `b-c`。
- 奇數長度正中間的字元不用跟誰比。
- `"Aba"` 的 `A` 和 `a` 不一樣，所以大小寫要不要算同一個字母，要先問（追問 1 會處理）。
- 空字串和一個字元都算回文。

### 4. 規律與做法

- **最直覺**：跟反轉後的自己比，`s == s[::-1]`。
- **雙指標**：`left` 從頭、`right` 從尾，一樣就往中間走，**一有不一樣就立刻回傳 False**；走到相遇都沒問題才回傳 True。
- 雙指標的好處：不用建新字串（O(1) 空間），而且不是回文時可以提早結束。

### 5. 程式

**用內建：跟反轉後的自己比**

```python
def is_palindrome_builtin(s):
    return s == s[::-1]
```

**解法一：左右指標**

```python
def is_palindrome_two_pointers(s):
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True
```

- 迴圈裡只寫「不一樣就回傳 False」，**「回傳 True」要等迴圈全部跑完**才知道。
- 空字串時 `right = -1`，`left < right` 一開始就是 False，直接回傳 True。

```python
for s in ["racecar", "abba", "abc", "Aba", ""]:
    print(repr(s), is_palindrome_builtin(s), is_palindrome_two_pointers(s))
```

<!-- output -->
```text
'racecar' True True
'abba' True True
'abc' False False
'Aba' False False
'' True True
```
<!-- /output -->

### 6. 逐行追蹤

`is_palindrome_two_pointers("abca")`：

<!-- gen: trace(is_palindrome_two_pointers("abca"), show=["left", "right", "s[left]", "s[right]"]) -->

| 步驟 | 行 | 這一行 | 結果 | left | right | s[left] | s[right] |
|---|---|---|---|---|---|---|---|
| 1 | 2 | `left, right = 0, len(s) - 1` |  | 0 | 3 | 'a' | 'a' |
| 2 | 3 | `while left < right:` | True | 0 | 3 | 'a' | 'a' |
| 3 | 4 | `if s[left] != s[right]:` | False | 0 | 3 | 'a' | 'a' |
| 4 | 6 | `left += 1` |  | 1 | 3 | 'b' | 'a' |
| 5 | 7 | `right -= 1` |  | 1 | 2 | 'b' | 'c' |
| 6 | 3 | `while left < right:` | True | 1 | 2 | 'b' | 'c' |
| 7 | 4 | `if s[left] != s[right]:` | True | 1 | 2 | 'b' | 'c' |
| 8 | 5 | `return False` | False | 1 | 2 | 'b' | 'c' |

<!-- /gen -->

第二圈 `s[1]` 是 `"b"`、`s[2]` 是 `"c"`，條件成立，直接回傳 False。

### 7. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| `s == s[::-1]` | O(n) | O(n)（建一個反轉的新字串） |
| 左右指標 | O(n)（最多比 n/2 次） | O(1) |

**一句話怎麼講**：「左右指標最多比 n 除以二次，時間 O(n)，只用兩個索引，空間 O(1)；用切片反轉比較好寫，但要多 O(n) 的空間。」

### 8. 常見錯誤

**錯誤 1：第一組一樣就回傳 True**

```python
def is_palindrome_early_true(s):
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        else:
            return True
    return True

print(is_palindrome_early_true("abca"), is_palindrome_two_pointers("abca"))
```

<!-- output -->
```text
True False
```
<!-- /output -->

只比了第一組（a 和 a）就下結論。要等所有配對都比完，才能說是回文。

**錯誤 2：`right` 從 `len(s)` 開始**

<!-- verify: error IndexError -->

```python
def is_palindrome_right_wrong(s):
    left, right = 0, len(s)
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

print(is_palindrome_right_wrong("abba"))
```

<!-- output -->
```text
IndexError: string index out of range
```
<!-- /output -->

### 9. 追問與變化題

**追問 1：忽略大小寫，而且只看英文字母和數字（LeetCode 125）？**

<details>
<summary>答案</summary>

雙指標遇到不是英數字的字元就跳過，比較時都轉小寫：

```python
def is_palindrome_alnum(s):
    left, right = 0, len(s) - 1
    while left < right:
        if not s[left].isalnum():
            left += 1
        elif not s[right].isalnum():
            right -= 1
        elif s[left].lower() != s[right].lower():
            return False
        else:
            left += 1
            right -= 1
    return True

print(is_palindrome_alnum("A man, a plan, a canal: Panama"))
print(is_palindrome_alnum("race a car"))
```

<!-- output -->
```text
True
False
```
<!-- /output -->

用內建的寫法是先清理再比：`t = "".join(ch.lower() for ch in s if ch.isalnum())`，再 `t == t[::-1]`，多用 O(n) 空間。

</details>

**追問 2：最多可以刪掉一個字元，能不能變成回文（LeetCode 680）？**

<details>
<summary>答案</summary>

照樣左右比，第一次遇到不一樣時，試兩種刪法：刪左邊那個或刪右邊那個，剩下的區間只要有一個是回文就行。

```python
def is_range_palindrome(s, left, right):
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True


def valid_palindrome_delete_one(s):
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return is_range_palindrome(s, left + 1, right) or is_range_palindrome(s, left, right - 1)
        left += 1
        right -= 1
    return True

print(valid_palindrome_delete_one("abca"), valid_palindrome_delete_one("abc"))
```

<!-- output -->
```text
True False
```
<!-- /output -->

`"abca"` 刪掉 `"c"`（或 `"b"`）就是回文；`"abc"` 刪哪一個都不行。時間還是 O(n)。

</details>

**追問 3：判斷整數是不是回文，而且不能轉字串？**

<details>
<summary>答案</summary>

把數字用 `% 10` 一位一位反轉，再跟原數字比，見[第 4 章的判斷回文數](04-numbers.md)。

</details>

### 10. 開場三句

我先確認一下，大小寫要算一樣嗎，空白和標點要不要跳過，還是整串字元完全比對就好？最簡單的寫法是跟反轉後的自己比，但那樣要多一份字串的空間，所以我會用兩個指標，一個從頭、一個從尾往中間走，一有不一樣就直接回傳 False。等兩個指標相遇都沒有不一樣，才回傳 True，這樣時間是 O(n)，空間是 O(1)，空字串也會直接回傳 True。

---

## 5.3 統計每個字元出現次數【常考】

<!-- solution: ch05_03_char_count -->

> 練習：[`practice/ch05_03_char_count.py`](practice/ch05_03_char_count.py) · 自我檢查：`python3 scripts/check.py ch05_03`

### 1. 題目

回傳一個 dict：key 是字元，value 是它在 `s` 裡出現幾次。大小寫視為不同字元，空白也算一個字元。

| 輸入 | 輸出 |
|---|---|
| `"banana"` | `{'b': 1, 'a': 3, 'n': 2}` |
| `"aA a"` | `{'a': 2, 'A': 1, ' ': 1}` |
| `""` | `{}` |

### 2. 開口先確認

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 大小寫要分開算嗎？ | 不分開就先 `lower()` | 分開 |
| 空白、標點要算嗎？ | 只算字母就要先過濾 | 都算 |
| 要回傳 dict，還是印出來？順序有要求嗎？ | 印出時常要求排序 | 回傳 dict，順序是第一次出現的順序 |
| 可以用 `collections.Counter` 嗎？ | 一行就完成 | 兩種都寫 |

### 3. 小數字手算

`"banana"` 先數正字：每個字元出現在哪些位置、一共幾次：

<!-- gen: table((["字元", "出現的位置", "次數"], [[c, [i for i, x in enumerate("banana") if x == c], "banana".count(c)] for c in dict.fromkeys("banana")])) -->

| 字元 | 出現的位置 | 次數 |
|---|---|---|
| b | [0] | 1 |
| a | [1, 3, 5] | 3 |
| n | [2, 4] | 2 |

<!-- /gen -->

- 要回傳的 dict 就是「字元 → 次數」這張表。
- 表的順序是 b、a、n，也就是**第一次出現的順序**，跟字母順序無關。Python 的 dict 會照放進去的順序排。
- 一個字元一個字元看的時候：沒看過的字元新增一格、從 1 開始；看過的就加 1（第 6 部分的追蹤就是這個過程）。

### 4. 規律與做法

- dict 就是那張「字元 → 次數」的表。
- 每個字元做一件事：`counts[ch] = counts.get(ch, 0) + 1`。`get(ch, 0)` 的意思是「有這個 key 就拿它的值，沒有就當作 0」，所以不用先判斷 key 存不存在。
- Python 3.7 之後 dict 會記住放進去的順序，所以結果的順序就是第一次出現的順序。

### 5. 程式

**用內建：`Counter`**

```python
from collections import Counter


def char_count_counter(s):
    return dict(Counter(s))
```

`Counter` 本身就是 dict 的子類別，轉成一般 dict 只是讓回傳的型別單純。

**解法一：自己用 dict 數**

```python
def char_count_dict(s):
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    return counts
```

不習慣 `get` 的話，寫成 if / else 也完全可以，面試時哪個順手寫哪個：

```python
def char_count_if(s):
    counts = {}
    for ch in s:
        if ch in counts:
            counts[ch] += 1
        else:
            counts[ch] = 1
    return counts


for s in ["banana", "aA a", ""]:
    print(repr(s), char_count_counter(s), char_count_dict(s), char_count_if(s))
```

<!-- output -->
```text
'banana' {'b': 1, 'a': 3, 'n': 2} {'b': 1, 'a': 3, 'n': 2} {'b': 1, 'a': 3, 'n': 2}
'aA a' {'a': 2, 'A': 1, ' ': 1} {'a': 2, 'A': 1, ' ': 1} {'a': 2, 'A': 1, ' ': 1}
'' {} {} {}
```
<!-- /output -->

### 6. 逐行追蹤

`char_count_dict("banana")`：

<!-- gen: trace(char_count_dict("banana"), show=["ch", "counts"]) -->

| 步驟 | 行 | 這一行 | 結果 | ch | counts |
|---|---|---|---|---|---|
| 1 | 2 | `counts = {}` |  |  | {} |
| 2 | 3 | `for ch in s:` |  | 'b' | {} |
| 3 | 4 | `counts[ch] = counts.get(ch, 0) + 1` |  | 'b' | {'b': 1} |
| 4 | 3 | `for ch in s:` |  | 'a' | {'b': 1} |
| 5 | 4 | `counts[ch] = counts.get(ch, 0) + 1` |  | 'a' | {'b': 1, 'a': 1} |
| 6 | 3 | `for ch in s:` |  | 'n' | {'b': 1, 'a': 1} |
| 7 | 4 | `counts[ch] = counts.get(ch, 0) + 1` |  | 'n' | {'b': 1, 'a': 1, 'n': 1} |
| 8 | 3 | `for ch in s:` |  | 'a' | {'b': 1, 'a': 1, 'n': 1} |
| 9 | 4 | `counts[ch] = counts.get(ch, 0) + 1` |  | 'a' | {'b': 1, 'a': 2, 'n': 1} |
| 10 | 3 | `for ch in s:` |  | 'n' | {'b': 1, 'a': 2, 'n': 1} |
| 11 | 4 | `counts[ch] = counts.get(ch, 0) + 1` |  | 'n' | {'b': 1, 'a': 2, 'n': 2} |
| 12 | 3 | `for ch in s:` |  | 'a' | {'b': 1, 'a': 2, 'n': 2} |
| 13 | 4 | `counts[ch] = counts.get(ch, 0) + 1` |  | 'a' | {'b': 1, 'a': 3, 'n': 2} |
| 14 | 3 | `for ch in s:` | 迴圈結束 | 'a' | {'b': 1, 'a': 3, 'n': 2} |
| 15 | 5 | `return counts` | {'b': 1, 'a': 3, 'n': 2} | 'a' | {'b': 1, 'a': 3, 'n': 2} |

<!-- /gen -->

### 7. 複雜度

時間 O(n)：每個字元做一次 dict 的查詢和更新，都是 O(1)。空間 O(k)，k 是不同字元的個數（最多 n 個）。

**一句話怎麼講**：「走一遍字串，每個字元在 dict 裡查詢和加一都是 O(1)，所以時間 O(n)；dict 的大小是不同字元的個數。」

### 8. 常見錯誤

**錯誤 1：沒有初始值就 `+= 1`**

<!-- verify: error KeyError -->

```python
def char_count_no_init(s):
    counts = {}
    for ch in s:
        counts[ch] += 1
    return counts

print(char_count_no_init("banana"))
```

<!-- output -->
```text
KeyError: 'b'
```
<!-- /output -->

第一次遇到 `"b"` 時表裡還沒有它，讀不到舊值。用 `get(ch, 0)` 或先判斷 `if ch in counts`。

**錯誤 2：每個字元都用 `s.count(ch)` 重新數**

```python
def char_count_slow(s):
    counts = {}
    for ch in s:
        counts[ch] = s.count(ch)
    return counts

print(char_count_slow("banana"))
```

<!-- output -->
```text
{'b': 1, 'a': 3, 'n': 2}
```
<!-- /output -->

答案是對的，但 `s.count(ch)` 每次都從頭掃到尾，n 個字元就掃 n 次，是 O(n²)。面試官會問「這個 count 的成本是多少？」，要能指出來。

### 9. 追問與變化題

**追問 1：出現最多次的字元是哪個？一樣多時取先出現的。**

<details>
<summary>答案</summary>

先計數，再走一遍找最大值。用 `>`（不是 `>=`），一樣多時才會留住先出現的那個：

```python
def most_common_char(s):
    counts = char_count_dict(s)
    best = None
    for ch in counts:
        if best is None or counts[ch] > counts[best]:
            best = ch
    return best

print(most_common_char("banana"), most_common_char("abab"), most_common_char(""))
```

<!-- output -->
```text
a a None
```
<!-- /output -->

內建寫法：`Counter(s).most_common(1)`。一樣的問題在陣列上見[第 6 章](06-arrays.md)。

</details>

**追問 2：只算英文字母、不分大小寫？**

<details>
<summary>答案</summary>

計數前先過濾、轉小寫：

```python
def letter_count(s):
    counts = {}
    for ch in s.lower():
        if ch.isalpha():
            counts[ch] = counts.get(ch, 0) + 1
    return counts

print(letter_count("Hello, World!"))
```

<!-- output -->
```text
{'h': 1, 'e': 1, 'l': 3, 'o': 2, 'w': 1, 'r': 1, 'd': 1}
```
<!-- /output -->

</details>

**追問 3：依次數由多到少印出來？**

<details>
<summary>答案</summary>

`sorted` 搭配 `key`，次數取負號就是由多到少。`sorted` 是穩定排序，次數一樣的會保留原本（第一次出現）的順序：

```python
counts = char_count_dict("mississippi")
for ch, n in sorted(counts.items(), key=lambda item: -item[1]):
    print(ch, n)
```

<!-- output -->
```text
i 4
s 4
p 2
m 1
```
<!-- /output -->

</details>

### 10. 開場三句

我先確認大小寫要不要分開算、空白和標點算不算，還有可以用 collections 的 Counter 嗎？如果可以，Counter 一行就數好了，不行的話我會自己開一個字典，key 是字元、value 是次數。走過字串的每個字元，用 get 拿目前的次數，沒有就當零，再加一，這樣時間是 O(n)，空間是不同字元的個數。

---

## 5.4 判斷兩個字串是否為相同字母重排【常考】

<!-- solution: ch05_04_anagram -->

> 練習：[`practice/ch05_04_anagram.py`](practice/ch05_04_anagram.py) · 自我檢查：`python3 scripts/check.py ch05_04`

### 1. 題目

判斷 `a` 和 `b` 是不是用完全一樣的字元（每個字元的個數也一樣）排出來的，也就是 anagram。大小寫視為不同字元。

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `"listen"`, `"silent"` | `True` | |
| `"rat"`, `"car"` | `False` | |
| `"aab"`, `"abb"` | `False` | 字母種類一樣，但個數不同 |
| `""`, `""` | `True` | |

### 2. 開口先確認

**容易看錯的地方**

- 不只是「用到的字母種類一樣」，**每個字母的個數**也要一樣。`"aab"` 和 `"abb"` 的字母種類都是 a、b，但不是 anagram。

**該反問的邊界**

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 大小寫算一樣嗎？ | `"Listen"`、`"silent"` | 不一樣 |
| 空白要算嗎？ | `"dormitory"`、`"dirty room"` 這種片語 | 算 |
| 只有小寫英文字母嗎？ | 是的話可以用長度 26 的 list 計數（追問 2） | 任何字元 |
| 可以用 `sorted` 或 `Counter` 嗎？ | 決定寫法 | 都寫 |

### 3. 小數字手算

**想法一：排序之後應該長得一樣**

<!-- gen: table((["字串", "排序後"], [[w, "".join(sorted(w))] for w in ("listen", "silent", "rat", "car")])) -->

| 字串 | 排序後 |
|---|---|
| listen | eilnst |
| silent | eilnst |
| rat | art |
| car | acr |

<!-- /gen -->

`listen`、`silent` 排序後都是 `eilnst`；`rat` 和 `car` 排序後不同。

**想法二：每個字母數一數，個數要一模一樣**

<!-- gen: table((["字串", "每個字元的個數"], [[w, {ch: w.count(ch) for ch in sorted(set(w))}] for w in ("aab", "abb", "listen", "silent")])) -->

| 字串 | 每個字元的個數 |
|---|---|
| aab | {'a': 2, 'b': 1} |
| abb | {'a': 1, 'b': 2} |
| listen | {'e': 1, 'i': 1, 'l': 1, 'n': 1, 's': 1, 't': 1} |
| silent | {'e': 1, 'i': 1, 'l': 1, 'n': 1, 's': 1, 't': 1} |

<!-- /gen -->

`aab` 有兩個 a，`abb` 只有一個，不一樣，所以是 False。

### 4. 規律與做法

- **排序**：兩邊都排序，相等就是 anagram。好寫，但排序是 O(n log n)。
- **計數**：長度不同直接 False；用 `a` 把每個字元的次數記下來，再用 `b` 的每個字元把次數扣回去，扣到某個字元已經是 0（`b` 比 `a` 多了這個字元）就回傳 False。長度一樣又全部扣得掉，就一定剛好扣完。

### 5. 程式

**解法一：排序後比較**

```python
def is_anagram_sorted(a, b):
    return sorted(a) == sorted(b)
```

`sorted(字串)` 回傳的是字元的 list，兩個 list 可以直接用 `==` 比。

**解法二：計數後扣回去**

```python
def is_anagram_count(a, b):
    if len(a) != len(b):
        return False
    counts = {}
    for ch in a:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in b:
        if counts.get(ch, 0) == 0:
            return False
        counts[ch] -= 1
    return True
```

```python
for a, b in [("listen", "silent"), ("rat", "car"), ("aab", "abb"), ("", "")]:
    print(repr(a), repr(b), is_anagram_sorted(a, b), is_anagram_count(a, b))
```

<!-- output -->
```text
'listen' 'silent' True True
'rat' 'car' False False
'aab' 'abb' False False
'' '' True True
```
<!-- /output -->

### 6. 逐行追蹤

`is_anagram_count("abb", "bab")`：

<!-- gen: trace(is_anagram_count("abb", "bab"), show=["ch", "counts"]) -->

| 步驟 | 行 | 這一行 | 結果 | ch | counts |
|---|---|---|---|---|---|
| 1 | 2 | `if len(a) != len(b):` | False |  |  |
| 2 | 4 | `counts = {}` |  |  | {} |
| 3 | 5 | `for ch in a:` |  | 'a' | {} |
| 4 | 6 | `counts[ch] = counts.get(ch, 0) + 1` |  | 'a' | {'a': 1} |
| 5 | 5 | `for ch in a:` |  | 'b' | {'a': 1} |
| 6 | 6 | `counts[ch] = counts.get(ch, 0) + 1` |  | 'b' | {'a': 1, 'b': 1} |
| 7 | 5 | `for ch in a:` |  | 'b' | {'a': 1, 'b': 1} |
| 8 | 6 | `counts[ch] = counts.get(ch, 0) + 1` |  | 'b' | {'a': 1, 'b': 2} |
| 9 | 5 | `for ch in a:` | 迴圈結束 | 'b' | {'a': 1, 'b': 2} |
| 10 | 7 | `for ch in b:` |  | 'b' | {'a': 1, 'b': 2} |
| 11 | 8 | `if counts.get(ch, 0) == 0:` | False | 'b' | {'a': 1, 'b': 2} |
| 12 | 10 | `counts[ch] -= 1` |  | 'b' | {'a': 1, 'b': 1} |
| 13 | 7 | `for ch in b:` |  | 'a' | {'a': 1, 'b': 1} |
| 14 | 8 | `if counts.get(ch, 0) == 0:` | False | 'a' | {'a': 1, 'b': 1} |
| 15 | 10 | `counts[ch] -= 1` |  | 'a' | {'a': 0, 'b': 1} |
| 16 | 7 | `for ch in b:` |  | 'b' | {'a': 0, 'b': 1} |
| 17 | 8 | `if counts.get(ch, 0) == 0:` | False | 'b' | {'a': 0, 'b': 1} |
| 18 | 10 | `counts[ch] -= 1` |  | 'b' | {'a': 0, 'b': 0} |
| 19 | 7 | `for ch in b:` | 迴圈結束 | 'b' | {'a': 0, 'b': 0} |
| 20 | 11 | `return True` | True | 'b' | {'a': 0, 'b': 0} |

<!-- /gen -->

第二個迴圈每看到 `b` 的一個字元就扣 1，最後 `counts` 全部是 0。

### 7. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 排序 | O(n log n) | O(n)（排序後的 list） |
| 計數 | O(n) | O(k)，k 是不同字元的個數 |

**一句話怎麼講**：「排序的寫法是 O(n log n)；用字典計數只要各走一遍，是 O(n)，空間是不同字元的數量，如果只有小寫字母就是固定 26 格，可以說是 O(1)。」

### 8. 常見錯誤

**錯誤 1：只比較 set**

```python
def is_anagram_set(a, b):
    return set(a) == set(b)

print(is_anagram_set("aab", "abb"), is_anagram_count("aab", "abb"))
```

<!-- output -->
```text
True False
```
<!-- /output -->

set 會把重複的字元去掉，個數的資訊不見了。

**錯誤 2：計數版忘了先比長度**

```python
def is_anagram_no_len(a, b):
    counts = {}
    for ch in a:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in b:
        if counts.get(ch, 0) == 0:
            return False
        counts[ch] -= 1
    return True

print(is_anagram_no_len("ab", "a"), is_anagram_count("ab", "a"))
```

<!-- output -->
```text
True False
```
<!-- /output -->

`b` 比較短時，扣完了也不會出錯，但 `a` 還有剩。先比長度，或最後檢查所有次數都是 0。

### 9. 追問與變化題

**追問 1：用內建一行寫？**

<details>
<summary>答案</summary>

`Counter` 可以直接用 `==` 比，會比較每個字元的次數：

```python
from collections import Counter

print(Counter("listen") == Counter("silent"), Counter("aab") == Counter("abb"))
```

<!-- output -->
```text
True False
```
<!-- /output -->

</details>

**追問 2：如果只有小寫英文字母呢？**

<details>
<summary>答案</summary>

用長度 26 的 list 計數，`ord(ch) - ord("a")` 把 a 到 z 對到 0 到 25：

```python
def is_anagram_26(a, b):
    if len(a) != len(b):
        return False
    counts = [0] * 26
    for ch in a:
        counts[ord(ch) - ord("a")] += 1
    for ch in b:
        counts[ord(ch) - ord("a")] -= 1
    for c in counts:
        if c != 0:
            return False
    return True

print(is_anagram_26("anagram", "nagaram"), is_anagram_26("rat", "car"))
```

<!-- output -->
```text
True False
```
<!-- /output -->

空間固定 26 格，是 O(1)。

</details>

**追問 3：把一堆單字裡互為 anagram 的分在同一組（LeetCode 49）？**

<details>
<summary>答案</summary>

同一組的單字排序後都一樣，就拿排序後的字串當 dict 的 key：

```python
def group_anagrams(words):
    groups = {}
    for w in words:
        key = "".join(sorted(w))
        if key not in groups:
            groups[key] = []
        groups[key].append(w)
    return list(groups.values())

print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
```

<!-- output -->
```text
[['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
```
<!-- /output -->

</details>

### 10. 開場三句

我先確認大小寫算不算一樣、空白要不要算，還有字元是不是只有小寫英文字母？最直覺的做法是兩個字串都排序再比較，好寫但時間是 O(n log n)。我會改成用字典計數，長度不同就直接回傳 False，先用第一個字串把每個字元的次數加上去，再用第二個字串扣回來，扣不下去就回傳 False，這樣是 O(n)。

---

## 5.5 找第一個不重複的字元【常考】

<!-- solution: ch05_05_first_unique_char -->

> 練習：[`practice/ch05_05_first_unique_char.py`](practice/ch05_05_first_unique_char.py) · 自我檢查：`python3 scripts/check.py ch05_05`

### 1. 題目

回傳 `s` 裡第一個只出現一次的字元；全部都有重複（或 `s` 是空字串）就回傳 `None`。

| 輸入 | 輸出 |
|---|---|
| `"leetcode"` | `"l"` |
| `"loveleetcode"` | `"v"` |
| `"swiss"` | `"w"` |
| `"aabb"` | `None` |
| `""` | `None` |

### 2. 開口先確認

**容易看錯的地方**

- 「第一個」是指**在原字串裡最早出現**的那個，不是字母順序最前面的。
- LeetCode 387 回傳的是**索引**，找不到回傳 -1；這題回傳字元，找不到回傳 `None`（見追問 1）。

**該反問的邊界**

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 回傳字元還是索引？ | 回傳型別不同 | 字元 |
| 找不到要回傳什麼？ | `None`、`-1`、`""` 都有人用 | `None` |
| 大小寫算同一個字元嗎？ | `"aA"` 的答案不同 | 不算 |
| 只有小寫字母嗎？ | 可以用 26 格的 list | 任何字元 |

### 3. 小數字手算

幾個例子，先把每個字元在**整串**出現幾次數出來，再從左往右找第一個次數是 1 的：

<!-- gen: table((["s", "每個字元出現幾次", "答案"], [[repr(t), {c: t.count(c) for c in t}, repr(first_unique_count(t))] for t in ["swiss", "leetcode", "aabb", ""]])) -->

| s | 每個字元出現幾次 | 答案 |
|---|---|---|
| 'swiss' | {'s': 3, 'w': 1, 'i': 1} | 'w' |
| 'leetcode' | {'l': 1, 'e': 3, 't': 1, 'c': 1, 'o': 1, 'd': 1} | 'l' |
| 'aabb' | {'a': 2, 'b': 2} | None |
| '' | {} | None |

<!-- /gen -->

- `"swiss"` 的 `"w"` 和 `"i"` 都只出現一次，答案是比較前面的 `"w"`，所以要**照原本的順序**找。
- 看到第一個 `"s"` 時，光看前面不知道它後面還會不會出現，所以要**先整串數完**，才能判斷。
- 全部都有重複（`"aabb"`）或空字串時沒有答案，回傳什麼要先問；這裡回傳 None。

### 4. 規律與做法

- **最直覺**：每個字元都去數它在整串出現幾次（`s.count(ch)`），第一個是 1 的就回傳。但每次數都要掃整串，是 O(n²)。
- **改進**：分兩遍。第一遍把每個字元的次數存進 dict；第二遍**照原字串的順序**走，遇到次數是 1 的就回傳。兩遍都是 O(n)。
- 第二遍一定要走原字串（或照第一次出現順序），才是「第一個」。

### 5. 程式

**解法一：每個字元都去數**

```python
def first_unique_brute(s):
    for ch in s:
        if s.count(ch) == 1:
            return ch
    return None
```

**解法二：先計數，再照順序找**

```python
def first_unique_count(s):
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in s:
        if counts[ch] == 1:
            return ch
    return None
```

```python
for s in ["leetcode", "loveleetcode", "swiss", "aabb", ""]:
    print(repr(s), first_unique_brute(s), first_unique_count(s))
```

<!-- output -->
```text
'leetcode' l l
'loveleetcode' v v
'swiss' w w
'aabb' None None
'' None None
```
<!-- /output -->

### 6. 逐行追蹤

`first_unique_count("swiss")`：

<!-- gen: trace(first_unique_count("swiss"), show=["ch", "counts"]) -->

| 步驟 | 行 | 這一行 | 結果 | ch | counts |
|---|---|---|---|---|---|
| 1 | 2 | `counts = {}` |  |  | {} |
| 2 | 3 | `for ch in s:` |  | 's' | {} |
| 3 | 4 | `counts[ch] = counts.get(ch, 0) + 1` |  | 's' | {'s': 1} |
| 4 | 3 | `for ch in s:` |  | 'w' | {'s': 1} |
| 5 | 4 | `counts[ch] = counts.get(ch, 0) + 1` |  | 'w' | {'s': 1, 'w': 1} |
| 6 | 3 | `for ch in s:` |  | 'i' | {'s': 1, 'w': 1} |
| 7 | 4 | `counts[ch] = counts.get(ch, 0) + 1` |  | 'i' | {'s': 1, 'w': 1, 'i': 1} |
| 8 | 3 | `for ch in s:` |  | 's' | {'s': 1, 'w': 1, 'i': 1} |
| 9 | 4 | `counts[ch] = counts.get(ch, 0) + 1` |  | 's' | {'s': 2, 'w': 1, 'i': 1} |
| 10 | 3 | `for ch in s:` |  | 's' | {'s': 2, 'w': 1, 'i': 1} |
| 11 | 4 | `counts[ch] = counts.get(ch, 0) + 1` |  | 's' | {'s': 3, 'w': 1, 'i': 1} |
| 12 | 3 | `for ch in s:` | 迴圈結束 | 's' | {'s': 3, 'w': 1, 'i': 1} |
| 13 | 5 | `for ch in s:` |  | 's' | {'s': 3, 'w': 1, 'i': 1} |
| 14 | 6 | `if counts[ch] == 1:` | False | 's' | {'s': 3, 'w': 1, 'i': 1} |
| 15 | 5 | `for ch in s:` |  | 'w' | {'s': 3, 'w': 1, 'i': 1} |
| 16 | 6 | `if counts[ch] == 1:` | True | 'w' | {'s': 3, 'w': 1, 'i': 1} |
| 17 | 7 | `return ch` | 'w' | 'w' | {'s': 3, 'w': 1, 'i': 1} |

<!-- /gen -->

第一個迴圈結束時 `counts` 是 s 三次、w 一次、i 一次；第二個迴圈看到 `"s"`（3 次）跳過，看到 `"w"`（1 次）就回傳。

### 7. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 每個字元都 `count` | O(n²) | O(1) |
| 先計數再找 | O(n)（兩遍） | O(k)，k 是不同字元的個數 |

**一句話怎麼講**：「用 count 每個字元都要掃整串，是 O(n 平方)；先用字典計數一遍、再照順序找一遍，兩遍都是 O(n)，多用不同字元個數的空間。」

### 8. 常見錯誤

**錯誤 1：在第一個迴圈裡就回傳**

```python
def first_unique_too_early(s):
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
        if counts[ch] == 1:
            return ch
    return None

print(first_unique_too_early("aabb"), first_unique_count("aabb"))
```

<!-- output -->
```text
a None
```
<!-- /output -->

看到第一個 `"a"` 時次數是 1，但後面還有另一個 `"a"`。還沒看完整串，不能下結論。

**錯誤 2：照字母順序找，而不是照原字串的順序**

```python
def first_unique_sorted(s):
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in sorted(counts):
        if counts[ch] == 1:
            return ch
    return None

print(first_unique_sorted("swiss"), first_unique_count("swiss"))
```

<!-- output -->
```text
i w
```
<!-- /output -->

`"i"` 在字母順序上比 `"w"` 前面，但在原字串裡比較後面。同樣的錯也會發生在走訪 set 的時候，而且 set 的順序每次執行可能不同，更難發現。

### 9. 追問與變化題

**追問 1：回傳索引，找不到回傳 -1（LeetCode 387）？**

<details>
<summary>答案</summary>

第二遍用 `enumerate` 同時拿索引和字元：

```python
def first_unique_index(s):
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    for i, ch in enumerate(s):
        if counts[ch] == 1:
            return i
    return -1

print(first_unique_index("leetcode"), first_unique_index("loveleetcode"), first_unique_index("aabb"))
```

<!-- output -->
```text
0 2 -1
```
<!-- /output -->

</details>

**追問 2：第二遍可以不走整個字串嗎？**

<details>
<summary>答案</summary>

可以走 `counts` 這個 dict：Python 3.7 之後 dict 會保留放進去的順序，也就是每個字元第一次出現的順序。字串很長但不同字元很少時（例如只有 26 個字母），第二遍從 O(n) 變成 O(26)：

```python
def first_unique_dict_order(s):
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in counts:
        if counts[ch] == 1:
            return ch
    return None

print(first_unique_dict_order("swiss"), first_unique_dict_order("loveleetcode"))
```

<!-- output -->
```text
w v
```
<!-- /output -->

面試時要講出「這依賴 dict 保留插入順序」。

</details>

### 10. 開場三句

我先確認是回傳字元還是索引，找不到的話要回傳什麼，還有大小寫算不算同一個字元？最直覺的做法是每個字元都用 count 去數，但每次都要掃整個字串，會是 O(n 平方)。我會分兩遍，第一遍用字典把每個字元的次數數好，第二遍照原本字串的順序找第一個次數是一的，這樣是 O(n)。

---

## 5.6 計算母音個數【常考】

<!-- solution: ch05_06_count_vowels -->

> 練習：[`practice/ch05_06_count_vowels.py`](practice/ch05_06_count_vowels.py) · 自我檢查：`python3 scripts/check.py ch05_06`

### 1. 題目

回傳 `s` 裡母音（a、e、i、o、u，大小寫都算）的個數。

| 輸入 | 輸出 |
|---|---|
| `"hello"` | `2` |
| `"Hello World"` | `3` |
| `"AEIOU"` | `5` |
| `"rhythm"` | `0` |
| `""` | `0` |

### 2. 開口先確認

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 大寫母音算嗎？ | `"Apple"` 的答案不同 | 算 |
| `y` 算母音嗎？ | 英文裡有時算 | 不算 |
| 只有英文嗎？ | 其他語言的母音不只這五個 | 只有英文 |

### 3. 小數字手算

把母音圈起來數：

<!-- gen: table((["s", "母音用 [ ] 標出來", "個數"], [[repr(t), "".join(f"[{c}]" if c in "aeiouAEIOU" else c for c in t), count_vowels_loop(t)] for t in ["Hello World", "AEIOU", "rhythm", "ok!"]])) -->

| s | 母音用 [ ] 標出來 | 個數 |
|---|---|---|
| 'Hello World' | H[e]ll[o] W[o]rld | 3 |
| 'AEIOU' | [A][E][I][O][U] | 5 |
| 'rhythm' | rhythm | 0 |
| 'ok!' | [o]k! | 1 |

<!-- /gen -->

- 大寫的母音也要算（`"AEIOU"`）。
- `"rhythm"` 一個母音都沒有；y 不算母音，但有些題目會算，要先問。
- 空白、標點、子音都直接跳過。

### 4. 規律與做法

- 走過每個字元，是母音就加 1。
- 「是不是母音」用 `ch in "aeiouAEIOU"`：`in` 用在字串上就是「這個字元有沒有出現在這串裡」。也可以先把整串 `lower()`，就只要比 `"aeiou"`。

### 5. 程式

**解法一：一個一個字元檢查**

```python
def count_vowels_loop(s):
    count = 0
    for ch in s:
        if ch in "aeiouAEIOU":
            count += 1
    return count
```

**用內建：轉小寫 + `sum`**

```python
def count_vowels_builtin(s):
    return sum(1 for ch in s.lower() if ch in "aeiou")
```

`sum(1 for ...)` 是「每個符合條件的字元算 1，加起來」。

```python
for s in ["hello", "Hello World", "AEIOU", "rhythm", ""]:
    print(repr(s), count_vowels_loop(s), count_vowels_builtin(s))
```

<!-- output -->
```text
'hello' 2 2
'Hello World' 3 3
'AEIOU' 5 5
'rhythm' 0 0
'' 0 0
```
<!-- /output -->

### 6. 逐行追蹤

`count_vowels_loop("Hello")`：

<!-- gen: trace(count_vowels_loop("Hello"), show=["ch", "count"]) -->

| 步驟 | 行 | 這一行 | 結果 | ch | count |
|---|---|---|---|---|---|
| 1 | 2 | `count = 0` |  |  | 0 |
| 2 | 3 | `for ch in s:` |  | 'H' | 0 |
| 3 | 4 | `if ch in "aeiouAEIOU":` | False | 'H' | 0 |
| 4 | 3 | `for ch in s:` |  | 'e' | 0 |
| 5 | 4 | `if ch in "aeiouAEIOU":` | True | 'e' | 0 |
| 6 | 5 | `count += 1` |  | 'e' | 1 |
| 7 | 3 | `for ch in s:` |  | 'l' | 1 |
| 8 | 4 | `if ch in "aeiouAEIOU":` | False | 'l' | 1 |
| 9 | 3 | `for ch in s:` |  | 'l' | 1 |
| 10 | 4 | `if ch in "aeiouAEIOU":` | False | 'l' | 1 |
| 11 | 3 | `for ch in s:` |  | 'o' | 1 |
| 12 | 4 | `if ch in "aeiouAEIOU":` | True | 'o' | 1 |
| 13 | 5 | `count += 1` |  | 'o' | 2 |
| 14 | 3 | `for ch in s:` | 迴圈結束 | 'o' | 2 |
| 15 | 6 | `return count` | 2 | 'o' | 2 |

<!-- /gen -->

### 7. 複雜度

時間 O(n)，空間 O(1)。`ch in "aeiouAEIOU"` 是在 10 個字元裡找，是固定的成本，算 O(1)。

**一句話怎麼講**：「每個字元檢查一次是不是在母音集合裡，母音只有固定幾個，所以時間 O(n)、空間 O(1)。」

### 8. 常見錯誤

**錯誤 1：`ch == "a" or "e" or ...`**

```python
def count_vowels_or_wrong(s):
    count = 0
    for ch in s:
        if ch == "a" or "e" or "i" or "o" or "u":
            count += 1
    return count

print(count_vowels_or_wrong("rhythm"), count_vowels_loop("rhythm"))
```

<!-- output -->
```text
6 0
```
<!-- /output -->

這行的意思是 `(ch == "a") or "e" or ...`，而 `"e"` 是非空字串，永遠是真，所以每個字元都被算進去。要寫 `ch == "a" or ch == "e" or ...`，或直接用 `ch in "aeiou"`。

**錯誤 2：忘了大寫**

```python
def count_vowels_lower_only(s):
    count = 0
    for ch in s:
        if ch in "aeiou":
            count += 1
    return count

print(count_vowels_lower_only("Apple"), count_vowels_loop("Apple"))
```

<!-- output -->
```text
1 2
```
<!-- /output -->

### 9. 追問與變化題

**追問 1：分別數每個母音各出現幾次？**

<details>
<summary>答案</summary>

先把五個母音都放進 dict（從 0 開始），這樣沒出現的也會顯示 0，順序也固定：

```python
def vowel_counts(s):
    counts = {"a": 0, "e": 0, "i": 0, "o": 0, "u": 0}
    for ch in s.lower():
        if ch in counts:
            counts[ch] += 1
    return counts

print(vowel_counts("Programming Is Fun"))
```

<!-- output -->
```text
{'a': 1, 'e': 0, 'i': 2, 'o': 1, 'u': 1}
```
<!-- /output -->

`ch in counts` 查的是 dict 的 key，是 O(1)。

</details>

**追問 2：數子音呢？**

<details>
<summary>答案</summary>

子音是「英文字母，但不是母音」，要先用 `isalpha()` 排除空白、數字和標點：

```python
def count_consonants(s):
    count = 0
    for ch in s.lower():
        if ch.isalpha() and ch not in "aeiou":
            count += 1
    return count

print(count_consonants("Hello World!"))
```

<!-- output -->
```text
7
```
<!-- /output -->

</details>

**追問 3：把母音都拿掉？**

<details>
<summary>答案</summary>

```python
def remove_vowels(s):
    return "".join(ch for ch in s if ch not in "aeiouAEIOU")

print(remove_vowels("Hello World"))
```

<!-- output -->
```text
Hll Wrld
```
<!-- /output -->

</details>

### 10. 開場三句

我先確認大寫的母音要不要算，還有 y 算不算母音？我的做法是走過字串的每個字元，如果這個字元在 a e i o u 大小寫這十個字元裡面，計數就加一。母音只有固定幾個，所以時間是 O(n)，空間是 O(1)。

---

## 5.7 反轉句子裡的單字順序【常考】

<!-- solution: ch05_07_reverse_words -->

> 練習：[`practice/ch05_07_reverse_words.py`](practice/ch05_07_reverse_words.py) · 自我檢查：`python3 scripts/check.py ch05_07`

### 1. 題目

把句子裡的單字順序反過來（單字本身不反轉）。單字之間可能有好幾個空白，前後也可能有空白；回傳的句子單字之間只留一個空白，前後不留空白。（LeetCode 151）

| 輸入 | 輸出 |
|---|---|
| `"the sky is blue"` | `"blue is sky the"` |
| `"  hello world  "` | `"world hello"` |
| `"a good   example"` | `"example good a"` |
| `""` | `""` |

### 2. 開口先確認

**容易看錯的地方**

- 反轉的是**單字的順序**，每個單字裡的字母順序不變。`"the sky"` 是 `"sky the"`，不是 `"yks eht"`。
- 多餘的空白要處理掉，這是這題最常錯的地方。

**該反問的邊界**

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 多個空白、前後空白要保留嗎？ | 決定用 `split()` 還是要自己保留空白 | 不保留，單字間一個空白 |
| 標點算單字的一部分嗎？ | `"hello, world"` | 算（只用空白切） |
| 可以用 `split()` 嗎？ | 不行就要自己掃字元 | 兩種都寫 |

### 3. 小數字手算

`"  hello world  "` 分三步：切出單字、反轉順序、用一個空白接回去：

<!-- gen: table((["步驟", "結果"], (lambda s: [["原字串", repr(s)], ["切出單字", s.split()], ["反轉順序", s.split()[::-1]], ["用一個空白接回去", repr(" ".join(s.split()[::-1]))]])("  hello world  "))) -->

| 步驟 | 結果 |
|---|---|
| 原字串 | '  hello world  ' |
| 切出單字 | ['hello', 'world'] |
| 反轉順序 | ['world', 'hello'] |
| 用一個空白接回去 | 'world hello' |

<!-- /gen -->

前後和中間多的空白，在「切出單字」這一步就不見了。

### 4. 規律與做法

- **用內建**：`s.split()` **不給參數**時，會用「一段連續的空白」來切，而且自動去掉前後空白，剛好是這題要的。切完 `[::-1]` 反轉，再 `" ".join()` 接回去。
- **不用 `split`**：自己掃字元。用 `word` 收集目前這個單字的字元；遇到空白時，如果 `word` 不是空的，就把它放進 `words`，然後清空。迴圈結束後**最後一個單字還在 `word` 裡**，要再放一次。最後從 `words` 的尾巴往前放進結果。

### 5. 程式

**用內建**

```python
def reverse_words_builtin(s):
    return " ".join(s.split()[::-1])
```

**解法一：自己掃字元切單字**

```python
def reverse_words_manual(s):
    words = []
    word = ""
    for ch in s:
        if ch == " ":
            if word != "":
                words.append(word)
            word = ""
        else:
            word += ch
    if word != "":
        words.append(word)
    result = []
    for i in range(len(words) - 1, -1, -1):
        result.append(words[i])
    return " ".join(result)
```

如果面試官連 `join` 都不讓用，最後一段改成用 `+=` 接，並在單字之間補一個空白即可；重點是切單字的那段。

```python
for s in ["the sky is blue", "  hello world  ", "a good   example", ""]:
    print(repr(s), repr(reverse_words_builtin(s)), repr(reverse_words_manual(s)))
```

<!-- output -->
```text
'the sky is blue' 'blue is sky the' 'blue is sky the'
'  hello world  ' 'world hello' 'world hello'
'a good   example' 'example good a' 'example good a'
'' '' ''
```
<!-- /output -->

### 6. 逐行追蹤

`reverse_words_manual(" hi  you")`（開頭一個空白、中間兩個空白），只列出動到 `word` 和 `words` 的那幾行（字串都加上引號，才看得到空白和空字串）：

<!-- gen: trace(reverse_words_manual(" hi  you"), show=["ch", "word", "words"], lines=["words.append(word)", 'word = ""', "word += ch"]) -->

| 步驟 | 行 | 這一行 | 結果 | ch | word | words |
|---|---|---|---|---|---|---|
| 1 | 3 | `word = ""` |  |  | '' | [] |
| 2 | 8 | `word = ""` |  | ' ' | '' | [] |
| 3 | 10 | `word += ch` |  | 'h' | 'h' | [] |
| 4 | 10 | `word += ch` |  | 'i' | 'hi' | [] |
| 5 | 7 | `words.append(word)` |  | ' ' | 'hi' | ['hi'] |
| 6 | 8 | `word = ""` |  | ' ' | '' | ['hi'] |
| 7 | 8 | `word = ""` |  | ' ' | '' | ['hi'] |
| 8 | 10 | `word += ch` |  | 'y' | 'y' | ['hi'] |
| 9 | 10 | `word += ch` |  | 'o' | 'yo' | ['hi'] |
| 10 | 10 | `word += ch` |  | 'u' | 'you' | ['hi'] |
| 11 | 12 | `words.append(word)` |  | 'u' | 'you' | ['hi', 'you'] |

<!-- /gen -->

- 第一個字元是空白，`word` 是空的，所以只是再清空一次，不會放進空字串。
- 中間兩個空白：第一個空白把 `"hi"` 放進去，第二個空白時 `word` 已經是空的，什麼都不放。
- 迴圈結束後 `"you"` 還在 `word` 裡，靠迴圈後面的那個 `if` 放進去。

### 7. 複雜度

時間 O(n)：每個字元看一次，每個單字放進去一次。空間 O(n)：要存所有單字和結果。

**一句話怎麼講**：「切單字走一遍、反轉和接回去再走一遍，都是 O(n)；因為要存單字和新的字串，空間也是 O(n)。」

### 8. 常見錯誤

**錯誤 1：用 `split(" ")`**

```python
def reverse_words_split_space(s):
    return " ".join(s.split(" ")[::-1])

print("a good   example".split(" "))
print(repr(reverse_words_split_space("a good   example")))
print(repr(reverse_words_split_space("  hello world  ")))
```

<!-- output -->
```text
['a', 'good', '', '', 'example']
'example   good a'
'  world hello  '
```
<!-- /output -->

`split(" ")` 每遇到一個空白就切一刀，連續空白之間會切出空字串，前後的空白也被保留下來。不給參數的 `split()` 才會把連續空白當成一個。

**錯誤 2：直接反轉整個字串**

```python
print("the sky is blue"[::-1])
print(reverse_words_builtin("the sky is blue"))
```

<!-- output -->
```text
eulb si yks eht
blue is sky the
```
<!-- /output -->

`[::-1]` 連單字裡的字母都反過來了。

**錯誤 3：自己切單字時，忘了最後一個單字**

```python
def reverse_words_forget_last(s):
    words = []
    word = ""
    for ch in s:
        if ch == " ":
            if word != "":
                words.append(word)
            word = ""
        else:
            word += ch
    return " ".join(words[::-1])

print(repr(reverse_words_forget_last("the sky is blue")))
```

<!-- output -->
```text
'is sky the'
```
<!-- /output -->

最後一個單字後面沒有空白，迴圈裡不會觸發「放進去」，要在迴圈結束後補一次。

### 9. 追問與變化題

**追問 1：反轉每個單字的字母，但單字順序不變（LeetCode 557）？**

<details>
<summary>答案</summary>

切出單字後，每個單字各自 `[::-1]`，順序不變：

```python
def reverse_each_word(s):
    return " ".join(word[::-1] for word in s.split())

print(reverse_each_word("Let's take LeetCode contest"))
```

<!-- output -->
```text
s'teL ekat edoCteeL tsetnoc
```
<!-- /output -->

</details>

**追問 2：如果給的是字元 list，要原地做、不用額外空間？**

<details>
<summary>答案</summary>

兩次反轉：先把整個 list 反轉（單字順序對了，但每個單字的字母反了），再把每個單字各自反轉回來。反轉用 [5.1](#51-反轉字串常考) 的左右指標交換，額外空間 O(1)。

```python
def reverse_range(chars, left, right):
    while left < right:
        chars[left], chars[right] = chars[right], chars[left]
        left += 1
        right -= 1


def reverse_words_in_place(chars):
    reverse_range(chars, 0, len(chars) - 1)
    start = 0
    for i in range(len(chars) + 1):
        if i == len(chars) or chars[i] == " ":
            reverse_range(chars, start, i - 1)
            start = i + 1

chars = list("the sky is blue")
reverse_words_in_place(chars)
print("".join(chars))
```

<!-- output -->
```text
blue is sky the
```
<!-- /output -->

這個版本假設單字之間剛好一個空白、前後沒有空白。

</details>

### 10. 開場三句

我先確認一下，是反轉單字的順序、單字裡的字母不動，然後多餘的空白要不要保留，可以用 split 嗎？如果可以，我會用不帶參數的 split，它會把連續的空白當成一個，也會去掉前後的空白，切完反轉再用一個空白接回去。如果不能用 split，我就自己掃每個字元，遇到空白就把收集好的單字放進陣列，記得迴圈結束後最後一個單字要再補進去，時間和空間都是 O(n)。

---

## 5.8 字串壓縮【加分】

<!-- solution: ch05_08_compress_string -->

> 練習：[`practice/ch05_08_compress_string.py`](practice/ch05_08_compress_string.py) · 自我檢查：`python3 scripts/check.py ch05_08`

### 1. 題目

把連續重複的字元寫成「字元 + 連續的個數」。

| 輸入 | 輸出 |
|---|---|
| `"aaabb"` | `"a3b2"` |
| `"aabcccccaaa"` | `"a2b1c5a3"` |
| `"abc"` | `"a1b1c1"` |
| `""` | `""` |

### 2. 開口先確認

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 是數「連續」的，還是整串總共幾個？ | `"aabaa"` 是 `a2b1a2` 還是 `a4b1` | 連續的 |
| 只出現 1 次要不要寫 1？ | `"abc"` 是 `a1b1c1` 還是 `abc` | 要寫 |
| 壓縮完沒有比較短，要回傳原字串嗎？ | 《Cracking the Coding Interview》的版本會這樣要求 | 不用（見追問 1） |

### 3. 小數字手算

先把字串切成「連續相同字元」的段落，每一段寫成「字元 + 長度」：

<!-- gen: table((["s", "切成段落", "壓縮後"], [[repr(t), " / ".join("".join(g) for _, g in __import__("itertools").groupby(t)) or "（沒有段落）", repr(compress_list(t))] for t in ["aaabb", "aabcccccaaa", "abc", "a", ""]])) -->

| s | 切成段落 | 壓縮後 |
|---|---|---|
| 'aaabb' | aaa / bb | 'a3b2' |
| 'aabcccccaaa' | aa / b / ccccc / aaa | 'a2b1c5a3' |
| 'abc' | a / b / c | 'a1b1c1' |
| 'a' | a | 'a1' |
| '' | （沒有段落） | '' |

<!-- /gen -->

- 長度 1 的段落也要寫 1（`"a"` → `"a1"`）。
- 同一個字元分開出現就是兩段（`"aabcccccaaa"` 的開頭和結尾都是 a）。
- `"abc"` 壓縮後反而變長，實際題目常要求「沒有變短就回傳原字串」，見追問。
- 寫程式時最容易漏的是**最後一段**：走到字串結尾時，最後一段還沒寫出來，要補上。

### 4. 規律與做法

- **解法一**：記住目前這段的字元 `current` 和個數 `count`。下一個字元一樣就 `count += 1`；不一樣就把 `current + str(count)` 接上去，再換成新的字元。迴圈結束後補最後一段。
- **解法二**：`i` 指著一段的開頭，`j` 從 `i` 往右走到第一個不一樣的字元，這段的長度就是 `j - i`；然後 `i` 跳到 `j`。每段一進一出，不需要「最後補一段」，空字串也自然處理。結果先放進 list，最後 `join`。

### 5. 程式

**解法一：跟目前這段的字元比**

```python
def compress_concat(s):
    if s == "":
        return ""
    result = ""
    current = s[0]
    count = 1
    for ch in s[1:]:
        if ch == current:
            count += 1
        else:
            result += current + str(count)
            current = ch
            count = 1
    result += current + str(count)
    return result
```

**解法二：找出每一段的頭和尾**

```python
def compress_list(s):
    parts = []
    i = 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        parts.append(s[i] + str(j - i))
        i = j
    return "".join(parts)
```

內外兩層 `while`，但 `j` 只會一路往右、不會回頭，整體還是 O(n)。

```python
for s in ["aaabb", "aabcccccaaa", "abc", ""]:
    print(repr(s), repr(compress_concat(s)), repr(compress_list(s)))
```

<!-- output -->
```text
'aaabb' 'a3b2' 'a3b2'
'aabcccccaaa' 'a2b1c5a3' 'a2b1c5a3'
'abc' 'a1b1c1' 'a1b1c1'
'' '' ''
```
<!-- /output -->

### 6. 逐行追蹤

`compress_list("aaabb")`：

<!-- gen: trace(compress_list("aaabb"), show=["i", "j", "parts"]) -->

| 步驟 | 行 | 這一行 | 結果 | i | j | parts |
|---|---|---|---|---|---|---|
| 1 | 2 | `parts = []` |  |  |  | [] |
| 2 | 3 | `i = 0` |  | 0 |  | [] |
| 3 | 4 | `while i < len(s):` | True | 0 |  | [] |
| 4 | 5 | `j = i` |  | 0 | 0 | [] |
| 5 | 6 | `while j < len(s) and s[j] == s[i]:` | True | 0 | 0 | [] |
| 6 | 7 | `j += 1` |  | 0 | 1 | [] |
| 7 | 6 | `while j < len(s) and s[j] == s[i]:` | True | 0 | 1 | [] |
| 8 | 7 | `j += 1` |  | 0 | 2 | [] |
| 9 | 6 | `while j < len(s) and s[j] == s[i]:` | True | 0 | 2 | [] |
| 10 | 7 | `j += 1` |  | 0 | 3 | [] |
| 11 | 6 | `while j < len(s) and s[j] == s[i]:` | False | 0 | 3 | [] |
| 12 | 8 | `parts.append(s[i] + str(j - i))` |  | 0 | 3 | ['a3'] |
| 13 | 9 | `i = j` |  | 3 | 3 | ['a3'] |
| 14 | 4 | `while i < len(s):` | True | 3 | 3 | ['a3'] |
| 15 | 5 | `j = i` |  | 3 | 3 | ['a3'] |
| 16 | 6 | `while j < len(s) and s[j] == s[i]:` | True | 3 | 3 | ['a3'] |
| 17 | 7 | `j += 1` |  | 3 | 4 | ['a3'] |
| 18 | 6 | `while j < len(s) and s[j] == s[i]:` | True | 3 | 4 | ['a3'] |
| 19 | 7 | `j += 1` |  | 3 | 5 | ['a3'] |
| 20 | 6 | `while j < len(s) and s[j] == s[i]:` | False | 3 | 5 | ['a3'] |
| 21 | 8 | `parts.append(s[i] + str(j - i))` |  | 3 | 5 | ['a3', 'b2'] |
| 22 | 9 | `i = j` |  | 5 | 5 | ['a3', 'b2'] |
| 23 | 4 | `while i < len(s):` | False | 5 | 5 | ['a3', 'b2'] |
| 24 | 10 | `return "".join(parts)` | 'a3b2' | 5 | 5 | ['a3', 'b2'] |

<!-- /gen -->

### 7. 複雜度

時間 O(n)：每個字元都只被 `j` 走過一次。空間 O(n)：結果字串。

**一句話怎麼講**：「雖然有兩層迴圈，但 j 只往右走、不回頭，每個字元只看一次，所以是 O(n)。」

### 8. 常見錯誤

**錯誤 1：忘了最後一段**

```python
def compress_forget_last(s):
    result = ""
    current = s[0]
    count = 1
    for ch in s[1:]:
        if ch == current:
            count += 1
        else:
            result += current + str(count)
            current = ch
            count = 1
    return result

print(compress_forget_last("aaabb"), compress_concat("aaabb"))
```

<!-- output -->
```text
a3 a3b2
```
<!-- /output -->

最後一段後面沒有「不一樣的字元」來觸發寫出，要在迴圈後補。解法二沒有這個問題。

**錯誤 2：用 `Counter` 數總數**

```python
from collections import Counter


def compress_counter(s):
    return "".join(ch + str(n) for ch, n in Counter(s).items())

print(compress_counter("aabaa"), compress_list("aabaa"))
```

<!-- output -->
```text
a4b1 a2b1a2
```
<!-- /output -->

`Counter` 數的是整串的總數，不管是不是連續。

### 9. 追問與變化題

**追問 1：壓縮後沒有變短，就回傳原字串？**

<details>
<summary>答案</summary>

```python
def compress_if_shorter(s):
    compressed = compress_list(s)
    if len(compressed) < len(s):
        return compressed
    return s

print(compress_if_shorter("aabcccccaaa"), compress_if_shorter("abc"))
```

<!-- output -->
```text
a2b1c5a3 abc
```
<!-- /output -->

</details>

**追問 2：解壓縮，例如 `"a12b3"` 還原？**

<details>
<summary>答案</summary>

個數可能不只一位數，所以要把連續的數字字元累積成一個數：

```python
def decompress(s):
    result = []
    i = 0
    while i < len(s):
        ch = s[i]
        i += 1
        count = 0
        while i < len(s) and s[i].isdigit():
            count = count * 10 + int(s[i])
            i += 1
        result.append(ch * count)
    return "".join(result)

print(decompress("a3b2"), decompress("a12b3"))
```

<!-- output -->
```text
aaabb aaaaaaaaaaaabbb
```
<!-- /output -->

</details>

### 10. 開場三句

我先確認是數連續重複的字元對吧，像 aabaa 是 a2b1a2，而且只出現一次也要寫一？我會用兩個指標，i 指著一段的開頭，j 往右走到第一個不一樣的字元，j 減 i 就是這段的長度。每段寫成字元加個數放進 list，最後再接起來，j 只往右走，所以時間是 O(n)。
