# 第 4 章 字串題【常考】

> **一句話重點**：Python 的字串**不能改**，要改就先轉成 list，改完再 `"".join()`；迴圈裡一直 `+=` 接字串，每次都會產生新字串。字串題大多靠三招：**切片 `[::-1]`**、**左右雙指標**、**用 dict 計數**。難的通常是邊界，開口先問：大小寫算不算一樣、空白和標點要不要管、空字串回傳什麼、能不能用 `[::-1]`、`split()`、`Counter` 這些內建。

| # | 題目 | 優先級 | 一句話 |
|---|---|---|---|
| 4.1 | [反轉字串與陣列](#41-反轉字串與陣列常考) | 【常考】 | 內建用 `[::-1]`；不用內建就左右指標交換往中間走，`left < right` 就停；字串要先轉 list 再 `join`，陣列原地換 |
| 4.2 | [判斷回文](#42-判斷回文常考) | 【常考】 | 左右指標往中間比，一有不同就回傳 False；先問大小寫和標點算不算 |
| 4.3 | [統計每個字元出現次數](#43-統計每個字元出現次數常考) | 【常考】 | `counts[ch] = counts.get(ch, 0) + 1`；內建用 `Counter` |
| 4.4 | [判斷兩個字串是否為相同字母重排](#44-判斷兩個字串是否為相同字母重排常考) | 【常考】 | 排序後相等（O(n log n)），或計數後相等（O(n)）；不能只比 set |
| 4.5 | [找第一個不重複的字元](#45-找第一個不重複的字元常考) | 【常考】 | 第一遍計數、第二遍**照原字串順序**找次數是 1 的 |
| 4.6 | [計算母音個數](#46-計算母音個數常考) | 【常考】 | `ch in "aeiouAEIOU"`；不要寫成 `ch == "a" or "e"` |
| 4.7 | [反轉句子裡的單字順序](#47-反轉句子裡的單字順序常考) | 【常考】 | `" ".join(s.split()[::-1])`；`split()` 不給參數才會吃掉多餘空白 |
| 4.8 | [字串壓縮](#48-字串壓縮加分) | 【加分】 | 數「連續」的同一個字元；迴圈結束後別忘了最後一段 |
| 4.9 | [字母重排分組](#49-字母重排分組常考) | 【常考】 | 排序後的字串當 dict 的 key，同一組的單字 key 都一樣；只有小寫字母時可以改用 26 個次數 |

這章用到的手法（雙指標、dict 計數）在[小抄第 3 節](cheatsheet.md#3-常用手法與適用題型)有整理。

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

## 4.1 反轉字串與陣列【常考】

<!-- solution: ch04_01_reverse_string -->

> 練習：[`practice/ch04_01_reverse_string.py`](practice/ch04_01_reverse_string.py) · 自我檢查：`python3 scripts/check.py ch04_01`

### 題目

1. **反轉字串**：回傳把字串 `s` 前後反過來的新字串。
2. **反轉陣列**：把 list `nums` 前後顛倒，**不用內建、原地修改**，不回傳。

| 反轉字串 | 輸出 |
|---|---|
| `"hello"` | `"olleh"` |
| `"ab"` | `"ba"` |
| `"a"` | `"a"` |
| `""` | `""` |

| 反轉陣列 | 改完的 `nums` |
|---|---|
| `[1, 2, 3, 4, 5]` | `[5, 4, 3, 2, 1]` |
| `[1, 2]` | `[2, 1]` |
| `[]` | `[]` |

### 解法

**字串，用內建**（面試官沒禁止時）

```python
def reverse_builtin(s):
    return s[::-1]
```

**字串，解法一：從後往前接**（最直覺）

```python
def reverse_loop(s):
    result = ""
    for i in range(len(s) - 1, -1, -1):
        result += s[i]
    return result
```

**字串，解法二：左右指標交換**（不用內建、也不靠 `+=`）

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

**陣列，不用內建：原地，左右交換**

```python
def reverse_array_in_place(nums):
    left, right = 0, len(nums) - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1
```

```python
nums = [1, 2, 3, 4, 5]
print(reverse_builtin(nums), nums)
print(reverse_array_in_place(nums), nums)
```

<!-- output -->
```text
[5, 4, 3, 2, 1] [1, 2, 3, 4, 5]
None [5, 4, 3, 2, 1]
```
<!-- /output -->

<details>
<summary>容易看錯的地方</summary>

- 字串是**回傳新字串**；陣列是**原地**反轉、不回傳東西。LeetCode 344 給的是字元的 list，也是原地反轉，就是第 2 小題。
- 反轉的是整串字元，不是單字順序（單字順序是 [4.7](#47-反轉句子裡的單字順序常考)）。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 可以用 `[::-1]`、`reversed()`、`reverse()` 嗎？ | 可以的話一行結束；通常會被要求自己寫 | 兩種都寫 |
| 給的是字串還是 list？要原地改嗎？ | 字串不能原地改；list 的 `[::-1]` 是新的，`reverse()` 是原地 | 字串回傳新的；list 原地改 |
| 空字串、空 list、只有一個？ | 迴圈要能跑 0 次 | 原樣 |

三個內建的差別：

| 寫法 | 原本的 list | 回傳 |
|---|---|---|
| `nums[::-1]` | 不變 | 新的 list |
| `nums.reverse()` | 被反轉 | `None` |
| `reversed(nums)` | 不變 | iterator，要 `list(...)` 才是 list |

</details>

<details>
<summary>規律與做法</summary>

- 長度 n 的字串，反轉後的第 k 個字元是原本的第 `n - 1 - k` 個。
- **從後往前接**：`i` 從 `n - 1` 走到 `0`，依序接上 `s[i]`。`range(n - 1, -1, -1)` 的結尾寫 `-1` 才會包含 0。
- **左右指標交換**：`left` 從頭、`right` 從尾，交換後往中間走，`left < right` 時才繼續。字串不能改，所以先轉 list，最後 `"".join()`。

**字串，解法二：左右指標交換**（不用內建、也不靠 `+=`）

- `chars[left], chars[right] = chars[right], chars[left]`：右邊先算完再同時指定，一行就完成交換，不需要暫存變數。
- 只走一半（`left < right`），每個位置只被換一次，交換的次數是 n // 2。

**陣列，不用內建：原地，左右交換**

- 跟字串的解法二一樣，只是 list 本來就能改，不用 `list()` 和 `join`，也不用回傳。
- `reverse_builtin` 的切片 `[::-1]` 對 list 一樣能用，但產生的是新的 list，原本的不變。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| `s[::-1]` | O(n) | O(n)（新字串） |
| 從後往前接 | O(n) 次迴圈，但每次 `+=` 可能複製整串，最壞 O(n²) | O(n) |
| 左右指標 | O(n)（只走一半，每次交換 O(1)） | O(n)（list，因為字串不能原地改） |
| 陣列原地交換 | O(n)（交換 n / 2 次） | O(1) |

**一句話怎麼講**：「每個字元處理一次，時間 O(n)；Python 字串不能改，所以一定要 O(n) 的空間放新的結果。用 += 接字串最壞會變 O(n²)，所以我用 list 交換再 join。陣列可以原地交換，空間是 O(1)。」

</details>

<details>
<summary>常見錯誤</summary>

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

**錯誤 4：陣列走完整個 list**

```python
def reverse_full_wrong(nums):
    n = len(nums)
    for i in range(n):
        nums[i], nums[n - 1 - i] = nums[n - 1 - i], nums[i]

nums = [1, 2, 3, 4, 5]
reverse_full_wrong(nums)
print(nums)
```

<!-- output -->
```text
[1, 2, 3, 4, 5]
```
<!-- /output -->

前半段換過去，後半段又換回來，等於反轉了兩次，回到原樣。`range(n // 2)` 才對。

**錯誤 5：接 `reverse()` 的回傳值**

```python
nums = [1, 2, 3]
result = nums.reverse()
print(result, nums)
```

<!-- output -->
```text
None [3, 2, 1]
```
<!-- /output -->

`reverse()` 原地修改、回傳 `None`。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：還有哪些內建寫法？**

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

**追問 2：可以用遞迴寫嗎？**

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

**追問 3：把 list 往右旋轉 k 步？**（`[1, 2, 3, 4, 5]`，k = 2 → `[4, 5, 1, 2, 3]`）

反轉三次：整個反轉，再分別反轉前 k 個和後面的。先把反轉寫成可以指定範圍的版本：

```python
def reverse_range(nums, left, right):
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1

def rotate_right(nums, k):
    n = len(nums)
    k = k % n
    reverse_range(nums, 0, n - 1)
    reverse_range(nums, 0, k - 1)
    reverse_range(nums, k, n - 1)

nums = [1, 2, 3, 4, 5]
rotate_right(nums, 2)
print(nums)
```

<!-- output -->
```text
[4, 5, 1, 2, 3]
```
<!-- /output -->

`k % n` 處理 k 比長度大的情況。時間 O(n)、空間 O(1)。可以用內建的話，`nums[-k:] + nums[:-k]` 最直接。

**追問 4：陣列可以用 `for` 迴圈寫嗎？**

可以，只跑前一半：

```python
def reverse_with_for(nums):
    n = len(nums)
    for i in range(n // 2):
        nums[i], nums[n - 1 - i] = nums[n - 1 - i], nums[i]

nums = [1, 2, 3, 4, 5]
reverse_with_for(nums)
print(nums)
```

<!-- output -->
```text
[5, 4, 3, 2, 1]
```
<!-- /output -->

</details>

---

## 4.2 判斷回文【常考】

<!-- solution: ch04_02_palindrome -->

> 練習：[`practice/ch04_02_palindrome.py`](practice/ch04_02_palindrome.py) · 自我檢查：`python3 scripts/check.py ch04_02`

### 題目

判斷字串 `s` 正著讀和反著讀是不是完全一樣（大小寫、空白、標點都要一樣）。

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `"racecar"` | `True` | |
| `"abba"` | `True` | 偶數長度 |
| `"abc"` | `False` | |
| `"Aba"` | `False` | 大小寫不同 |
| `""` | `True` | 空字串反過來還是空字串 |

### 解法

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

<details>
<summary>容易看錯的地方</summary>

- 很多題目（例如 LeetCode 125）其實是「**忽略大小寫、只看英文字母和數字**」，跟這題的「完全比對」不一樣，一定要先問（見追問 1）。
- 回傳的是 True / False，不是印出來。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 大小寫算一樣嗎？ | `"Aba"` 的答案會不同 | 不一樣 |
| 空白、標點要跳過嗎？ | `"race car"` 的答案會不同 | 不跳過 |
| 空字串算回文嗎？ | 迴圈一次都不會跑 | 算（回傳 True） |
| 可以用 `s[::-1]` 嗎？ | 會被要求不用額外空間 | 兩種都寫 |

</details>

<details>
<summary>規律與做法</summary>

- **最直覺**：跟反轉後的自己比，`s == s[::-1]`。
- **雙指標**：`left` 從頭、`right` 從尾，一樣就往中間走，**一有不一樣就立刻回傳 False**；走到相遇都沒問題才回傳 True。
- 雙指標的好處：不用建新字串（O(1) 空間），而且不是回文時可以提早結束。

**解法一：左右指標**

- 迴圈裡只寫「不一樣就回傳 False」，**「回傳 True」要等迴圈全部跑完**才知道。
- 空字串時 `right = -1`，`left < right` 一開始就是 False，直接回傳 True。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| `s == s[::-1]` | O(n) | O(n)（建一個反轉的新字串） |
| 左右指標 | O(n)（最多比 n/2 次） | O(1) |

**一句話怎麼講**：「左右指標最多比 n 除以二次，時間 O(n)，只用兩個索引，空間 O(1)；用切片反轉比較好寫，但要多 O(n) 的空間。」

</details>

<details>
<summary>常見錯誤</summary>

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

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：忽略大小寫，而且只看英文字母和數字（LeetCode 125）？**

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

**追問 2：最多可以刪掉一個字元，能不能變成回文（LeetCode 680）？**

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

**追問 3：判斷整數是不是回文，而且不能轉字串？**

把數字用 `% 10` 一位一位反轉，再跟原數字比，見 [3.5 反轉整數與回文數](03-numbers.md#35-反轉整數與回文數常考)。

</details>

---

## 4.3 統計每個字元出現次數【常考】

<!-- solution: ch04_03_char_count -->

> 練習：[`practice/ch04_03_char_count.py`](practice/ch04_03_char_count.py) · 自我檢查：`python3 scripts/check.py ch04_03`

### 題目

回傳一個 dict：key 是字元，value 是它在 `s` 裡出現幾次。大小寫視為不同字元，空白也算一個字元。

| 輸入 | 輸出 |
|---|---|
| `"banana"` | `{'b': 1, 'a': 3, 'n': 2}` |
| `"aA a"` | `{'a': 2, 'A': 1, ' ': 1}` |
| `""` | `{}` |

### 解法

**用內建：`Counter`**

```python
from collections import Counter


def char_count_counter(s):
    return dict(Counter(s))
```

**解法一：自己用 dict 數**

```python
def char_count_dict(s):
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    return counts
```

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

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 大小寫要分開算嗎？ | 不分開就先 `lower()` | 分開 |
| 空白、標點要算嗎？ | 只算字母就要先過濾 | 都算 |
| 要回傳 dict，還是印出來？順序有要求嗎？ | 印出時常要求排序 | 回傳 dict，順序是第一次出現的順序 |
| 可以用 `collections.Counter` 嗎？ | 一行就完成 | 兩種都寫 |

</details>

<details>
<summary>規律與做法</summary>

- dict 就是那張「字元 → 次數」的表。
- 每個字元做一件事：`counts[ch] = counts.get(ch, 0) + 1`。`get(ch, 0)` 的意思是「有這個 key 就拿它的值，沒有就當作 0」，所以不用先判斷 key 存不存在。
- Python 3.7 之後 dict 會記住放進去的順序，所以結果的順序就是第一次出現的順序。

**用內建：`Counter`**

`Counter` 本身就是 dict 的子類別，轉成一般 dict 只是讓回傳的型別單純。

**解法一：自己用 dict 數**

不習慣 `get` 的話，寫成 if / else 也完全可以，面試時哪個順手寫哪個：

</details>

<details>
<summary>複雜度</summary>

時間 O(n)：每個字元做一次 dict 的查詢和更新，都是 O(1)。空間 O(k)，k 是不同字元的個數（最多 n 個）。

**一句話怎麼講**：「走一遍字串，每個字元在 dict 裡查詢和加一都是 O(1)，所以時間 O(n)；dict 的大小是不同字元的個數。」

</details>

<details>
<summary>常見錯誤</summary>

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

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：出現最多次的字元是哪個？一樣多時取先出現的。**

這就是 [5.8 找出現最多次的元素](05-arrays.md#58-找出現最多次的元素常考)，只是把 list 換成字串：先計數，再走一遍找最大值，用 `>`（不是 `>=`）才會留住先出現的那個。內建寫法：`Counter(s).most_common(1)`。

**追問 2：只算英文字母、不分大小寫？**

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

**追問 3：依次數由多到少印出來？**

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

---

## 4.4 判斷兩個字串是否為相同字母重排【常考】

<!-- solution: ch04_04_anagram -->

> 練習：[`practice/ch04_04_anagram.py`](practice/ch04_04_anagram.py) · 自我檢查：`python3 scripts/check.py ch04_04`

### 題目

判斷 `a` 和 `b` 是不是用完全一樣的字元（每個字元的個數也一樣）排出來的，也就是 anagram。大小寫視為不同字元。

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `"listen"`, `"silent"` | `True` | |
| `"rat"`, `"car"` | `False` | |
| `"aab"`, `"abb"` | `False` | 字母種類一樣，但個數不同 |
| `""`, `""` | `True` | |

### 解法

**解法一：排序後比較**

```python
def is_anagram_sorted(a, b):
    return sorted(a) == sorted(b)
```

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

<details>
<summary>容易看錯的地方</summary>

- 不只是「用到的字母種類一樣」，**每個字母的個數**也要一樣。`"aab"` 和 `"abb"` 的字母種類都是 a、b，但不是 anagram。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 大小寫算一樣嗎？ | `"Listen"`、`"silent"` | 不一樣 |
| 空白要算嗎？ | `"dormitory"`、`"dirty room"` 這種片語 | 算 |
| 只有小寫英文字母嗎？ | 是的話可以用長度 26 的 list 計數（追問 2） | 任何字元 |
| 可以用 `sorted` 或 `Counter` 嗎？ | 決定寫法 | 都寫 |

</details>

<details>
<summary>規律與做法</summary>

- **排序**：兩邊都排序，相等就是 anagram。好寫，但排序是 O(n log n)。
- **計數**：長度不同直接 False；用 `a` 把每個字元的次數記下來，再用 `b` 的每個字元把次數扣回去，扣到某個字元已經是 0（`b` 比 `a` 多了這個字元）就回傳 False。長度一樣又全部扣得掉，就一定剛好扣完。

**解法一：排序後比較**

`sorted(字串)` 回傳的是字元的 list，兩個 list 可以直接用 `==` 比。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| 排序 | O(n log n) | O(n)（排序後的 list） |
| 計數 | O(n) | O(k)，k 是不同字元的個數 |

**一句話怎麼講**：「排序的寫法是 O(n log n)；用字典計數只要各走一遍，是 O(n)，空間是不同字元的數量，如果只有小寫字母就是固定 26 格，可以說是 O(1)。」

</details>

<details>
<summary>常見錯誤</summary>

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

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：用內建一行寫？**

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

**追問 2：如果只有小寫英文字母呢？**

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

**追問 3：把一堆單字裡互為 anagram 的分在同一組（LeetCode 49）？**

同一組的單字排序後都一樣，拿排序後的字串當 dict 的 key。完整的題目在 [4.9 字母重排分組](#49-字母重排分組常考)。

</details>

---

## 4.5 找第一個不重複的字元【常考】

<!-- solution: ch04_05_first_unique_char -->

> 練習：[`practice/ch04_05_first_unique_char.py`](practice/ch04_05_first_unique_char.py) · 自我檢查：`python3 scripts/check.py ch04_05`

### 題目

回傳 `s` 裡第一個只出現一次的字元；全部都有重複（或 `s` 是空字串）就回傳 `None`。

| 輸入 | 輸出 |
|---|---|
| `"leetcode"` | `"l"` |
| `"loveleetcode"` | `"v"` |
| `"swiss"` | `"w"` |
| `"aabb"` | `None` |
| `""` | `None` |

### 解法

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

<details>
<summary>容易看錯的地方</summary>

- 「第一個」是指**在原字串裡最早出現**的那個，不是字母順序最前面的。
- LeetCode 387 回傳的是**索引**，找不到回傳 -1；這題回傳字元，找不到回傳 `None`（見追問 1）。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 回傳字元還是索引？ | 回傳型別不同 | 字元 |
| 找不到要回傳什麼？ | `None`、`-1`、`""` 都有人用 | `None` |
| 大小寫算同一個字元嗎？ | `"aA"` 的答案不同 | 不算 |
| 只有小寫字母嗎？ | 可以用 26 格的 list | 任何字元 |

</details>

<details>
<summary>規律與做法</summary>

- **最直覺**：每個字元都去數它在整串出現幾次（`s.count(ch)`），第一個是 1 的就回傳。但每次數都要掃整串，是 O(n²)。
- **改進**：分兩遍。第一遍把每個字元的次數存進 dict；第二遍**照原字串的順序**走，遇到次數是 1 的就回傳。兩遍都是 O(n)。
- 第二遍一定要走原字串（或照第一次出現順序），才是「第一個」。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| 每個字元都 `count` | O(n²) | O(1) |
| 先計數再找 | O(n)（兩遍） | O(k)，k 是不同字元的個數 |

**一句話怎麼講**：「用 count 每個字元都要掃整串，是 O(n 平方)；先用字典計數一遍、再照順序找一遍，兩遍都是 O(n)，多用不同字元個數的空間。」

</details>

<details>
<summary>常見錯誤</summary>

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

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：回傳索引，找不到回傳 -1（LeetCode 387）？**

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

**追問 2：第二遍可以不走整個字串嗎？**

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

---

## 4.6 計算母音個數【常考】

<!-- solution: ch04_06_count_vowels -->

> 練習：[`practice/ch04_06_count_vowels.py`](practice/ch04_06_count_vowels.py) · 自我檢查：`python3 scripts/check.py ch04_06`

### 題目

回傳 `s` 裡母音（a、e、i、o、u，大小寫都算）的個數。

| 輸入 | 輸出 |
|---|---|
| `"hello"` | `2` |
| `"Hello World"` | `3` |
| `"AEIOU"` | `5` |
| `"rhythm"` | `0` |
| `""` | `0` |

### 解法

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

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 大寫母音算嗎？ | `"Apple"` 的答案不同 | 算 |
| `y` 算母音嗎？ | 英文裡有時算 | 不算 |
| 只有英文嗎？ | 其他語言的母音不只這五個 | 只有英文 |

</details>

<details>
<summary>規律與做法</summary>

- 走過每個字元，是母音就加 1。
- 「是不是母音」用 `ch in "aeiouAEIOU"`：`in` 用在字串上就是「這個字元有沒有出現在這串裡」。也可以先把整串 `lower()`，就只要比 `"aeiou"`。

**用內建：轉小寫 + `sum`**

`sum(1 for ...)` 是「每個符合條件的字元算 1，加起來」。

</details>

<details>
<summary>複雜度</summary>

時間 O(n)，空間 O(1)。`ch in "aeiouAEIOU"` 是在 10 個字元裡找，是固定的成本，算 O(1)。

**一句話怎麼講**：「每個字元檢查一次是不是在母音集合裡，母音只有固定幾個，所以時間 O(n)、空間 O(1)。」

</details>

<details>
<summary>常見錯誤</summary>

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

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：分別數每個母音各出現幾次？**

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

**追問 2：數子音呢？**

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

**追問 3：把母音都拿掉？**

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

---

## 4.7 反轉句子裡的單字順序【常考】

<!-- solution: ch04_07_reverse_words -->

> 練習：[`practice/ch04_07_reverse_words.py`](practice/ch04_07_reverse_words.py) · 自我檢查：`python3 scripts/check.py ch04_07`

### 題目

把句子裡的單字順序反過來（單字本身不反轉）。單字之間可能有好幾個空白，前後也可能有空白；回傳的句子單字之間只留一個空白，前後不留空白。（LeetCode 151）

| 輸入 | 輸出 |
|---|---|
| `"the sky is blue"` | `"blue is sky the"` |
| `"  hello world  "` | `"world hello"` |
| `"a good   example"` | `"example good a"` |
| `""` | `""` |

### 解法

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

<details>
<summary>容易看錯的地方</summary>

- 反轉的是**單字的順序**，每個單字裡的字母順序不變。`"the sky"` 是 `"sky the"`，不是 `"yks eht"`。
- 多餘的空白要處理掉，這是這題最常錯的地方。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 多個空白、前後空白要保留嗎？ | 決定用 `split()` 還是要自己保留空白 | 不保留，單字間一個空白 |
| 標點算單字的一部分嗎？ | `"hello, world"` | 算（只用空白切） |
| 可以用 `split()` 嗎？ | 不行就要自己掃字元 | 兩種都寫 |

</details>

<details>
<summary>規律與做法</summary>

- **用內建**：`s.split()` **不給參數**時，會用「一段連續的空白」來切，而且自動去掉前後空白，剛好是這題要的。切完 `[::-1]` 反轉，再 `" ".join()` 接回去。
- **不用 `split`**：自己掃字元。用 `word` 收集目前這個單字的字元；遇到空白時，如果 `word` 不是空的，就把它放進 `words`，然後清空。迴圈結束後**最後一個單字還在 `word` 裡**，要再放一次。最後從 `words` 的尾巴往前放進結果。

**解法一：自己掃字元切單字**

如果面試官連 `join` 都不讓用，最後一段改成用 `+=` 接，並在單字之間補一個空白即可；重點是切單字的那段。

</details>

<details>
<summary>複雜度</summary>

時間 O(n)：每個字元看一次，每個單字放進去一次。空間 O(n)：要存所有單字和結果。

**一句話怎麼講**：「切單字走一遍、反轉和接回去再走一遍，都是 O(n)；因為要存單字和新的字串，空間也是 O(n)。」

</details>

<details>
<summary>常見錯誤</summary>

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

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：反轉每個單字的字母，但單字順序不變（LeetCode 557）？**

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

**追問 2：如果給的是字元 list，要原地做、不用額外空間？**

兩次反轉：先把整個 list 反轉（單字順序對了，但每個單字的字母反了），再把每個單字各自反轉回來。反轉用 [4.1](#41-反轉字串與陣列常考) 的左右指標交換，額外空間 O(1)。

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

---

## 4.8 字串壓縮【加分】

<!-- solution: ch04_08_compress_string -->

> 練習：[`practice/ch04_08_compress_string.py`](practice/ch04_08_compress_string.py) · 自我檢查：`python3 scripts/check.py ch04_08`

### 題目

把連續重複的字元寫成「字元 + 連續的個數」。

| 輸入 | 輸出 |
|---|---|
| `"aaabb"` | `"a3b2"` |
| `"aabcccccaaa"` | `"a2b1c5a3"` |
| `"abc"` | `"a1b1c1"` |
| `""` | `""` |

### 解法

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

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 是數「連續」的，還是整串總共幾個？ | `"aabaa"` 是 `a2b1a2` 還是 `a4b1` | 連續的 |
| 只出現 1 次要不要寫 1？ | `"abc"` 是 `a1b1c1` 還是 `abc` | 要寫 |
| 壓縮完沒有比較短，要回傳原字串嗎？ | 《Cracking the Coding Interview》的版本會這樣要求 | 不用（見追問 1） |

</details>

<details>
<summary>規律與做法</summary>

- **解法一**：記住目前這段的字元 `current` 和個數 `count`。下一個字元一樣就 `count += 1`；不一樣就把 `current + str(count)` 接上去，再換成新的字元。迴圈結束後補最後一段。
- **解法二**：`i` 指著一段的開頭，`j` 從 `i` 往右走到第一個不一樣的字元，這段的長度就是 `j - i`；然後 `i` 跳到 `j`。每段一進一出，不需要「最後補一段」，空字串也自然處理。結果先放進 list，最後 `join`。

**解法二：找出每一段的頭和尾**

內外兩層 `while`，但 `j` 只會一路往右、不會回頭，整體還是 O(n)。

</details>

<details>
<summary>複雜度</summary>

時間 O(n)：每個字元都只被 `j` 走過一次。空間 O(n)：結果字串。

**一句話怎麼講**：「雖然有兩層迴圈，但 j 只往右走、不回頭，每個字元只看一次，所以是 O(n)。」

</details>

<details>
<summary>常見錯誤</summary>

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

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：壓縮後沒有變短，就回傳原字串？**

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

**追問 2：解壓縮，例如 `"a12b3"` 還原？**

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

---

## 4.9 字母重排分組【常考】

<!-- solution: ch04_09_group_anagrams -->

> 練習：[`practice/ch04_09_group_anagrams.py`](practice/ch04_09_group_anagrams.py) · 自我檢查：`python3 scripts/check.py ch04_09`

### 題目

給一串只有小寫英文字母的單字，把互為 anagram 的單字分在同一組（判斷 anagram 見 [4.4](#44-判斷兩個字串是否為相同字母重排常考)）。組的順序照「這組第一個單字出現的位置」，組內照原本的順序。（LeetCode 49）

| 輸入 | 輸出 |
|---|---|
| `["eat", "tea", "tan", "ate", "nat", "bat"]` | `[["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]` |
| `[""]` | `[[""]]` |
| `[]` | `[]` |

### 解法

**最直覺：跟已經有的組一個一個比**

```python
def group_anagrams_compare(words):
    groups = []
    for w in words:
        found = False
        for g in groups:
            if sorted(g[0]) == sorted(w):
                g.append(w)
                found = True
                break
        if not found:
            groups.append([w])
    return groups
```

**解法一：排序後的字串當 dict 的 key**（面試的主解）

```python
def group_anagrams_sorted(words):
    groups = {}
    for w in words:
        key = "".join(sorted(w))
        if key not in groups:
            groups[key] = []
        groups[key].append(w)
    return list(groups.values())
```

**解法二：26 個字母的次數當 key**

```python
def group_anagrams_count(words):
    groups = {}
    for w in words:
        counts = [0] * 26
        for ch in w:
            counts[ord(ch) - ord("a")] += 1
        key = tuple(counts)
        if key not in groups:
            groups[key] = []
        groups[key].append(w)
    return list(groups.values())
```

```python
words = ["eat", "tea", "tan", "ate", "nat", "bat"]
print(group_anagrams_compare(words))
print(group_anagrams_sorted(words))
print(group_anagrams_count(words))
print(group_anagrams_sorted([""]), group_anagrams_sorted([]))
```

<!-- output -->
```text
[['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
[['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
[['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
[['']] []
```
<!-- /output -->

<details>
<summary>容易看錯的地方</summary>

- 回傳的是**分好的組**（list 裡面裝 list），不是 True / False。
- 字母種類一樣但個數不同的不算同一組：`"aab"` 和 `"abb"` 要分開。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 只有小寫英文字母嗎？ | 是的話可以用長度 26 的計數當 key（解法二） | 是 |
| 組的順序、組內的順序有要求嗎？ | LeetCode 說任意順序都可以；自己寫測試時要固定 | 照第一次出現的順序 |
| 有空字串、重複的單字嗎？ | 空字串自己一組；重複的單字放同一組 | 可能有 |

</details>

<details>
<summary>規律與做法</summary>

- 互為 anagram 的單字，**排序後會變成同一個字串**：`"eat"`、`"tea"`、`"ate"` 排序後都是 `"aet"`。所以拿「排序後的字串」當 dict 的 key，value 是這組的單字。
- 最直覺的做法是每個單字都跟已經有的每一組比一次，組越多越慢；改成 dict 之後，每個單字只要算一次 key、查一次 dict。
- 另一種 key 是「a 到 z 各出現幾次」：同一組的單字次數一定一樣。list 不能當 dict 的 key，要轉成 `tuple`。
- Python 3.7 之後 dict 會照放進去的順序，所以 `list(groups.values())` 的組就是照第一次出現的順序排的。

**解法一：排序後的字串當 dict 的 key**（面試的主解）

`sorted(w)` 回傳的是字元的 list，要用 `"".join(...)` 接回字串才能當 key。

</details>

<details>
<summary>複雜度</summary>

n 個單字、每個單字最長 k 個字母：

| 寫法 | 時間 | 空間 |
|---|---|---|
| 跟每一組比 | O(n × 組數 × k log k)，最壞 O(n² k log k) | O(nk) |
| 排序後當 key | O(n × k log k) | O(nk) |
| 次數當 key | O(n × k) | O(nk) |

**一句話怎麼講**：「每個單字排序一次拿到 key，再查一次 dict，總共 O(n k log k)；只有小寫字母的話，改用 26 個次數當 key，就是 O(nk)。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：直接拿 `sorted(w)` 當 key**

<!-- verify: error TypeError -->

```python
def group_list_key(words):
    groups = {}
    for w in words:
        key = sorted(w)
        if key not in groups:
            groups[key] = []
        groups[key].append(w)
    return list(groups.values())

print(group_list_key(["eat", "tea"]))
```

<!-- output -->
```text
TypeError: unhashable type: 'list'
```
<!-- /output -->

`sorted(w)` 是 list，list 可以改，所以不能當 dict 的 key。要用 `"".join(sorted(w))` 或 `tuple(sorted(w))`。

**錯誤 2：拿 set 當 key**

```python
def group_set_key(words):
    groups = {}
    for w in words:
        key = frozenset(w)
        if key not in groups:
            groups[key] = []
        groups[key].append(w)
    return list(groups.values())

print(group_set_key(["aab", "abb", "ab"]))
print(group_anagrams_sorted(["aab", "abb", "ab"]))
```

<!-- output -->
```text
[['aab', 'abb', 'ab']]
[['aab'], ['abb'], ['ab']]
```
<!-- /output -->

set 會把重複的字母去掉，個數的資訊不見了，跟 4.4 的錯誤 1 一樣。

**錯誤 3：沒先建好空的 list 就 append**

<!-- verify: error KeyError -->

```python
def group_no_init(words):
    groups = {}
    for w in words:
        key = "".join(sorted(w))
        groups[key].append(w)
    return list(groups.values())

print(group_no_init(["eat", "tea"]))
```

<!-- output -->
```text
KeyError: 'aet'
```
<!-- /output -->

第一次遇到某個 key 時，dict 裡還沒有它。要先放一個空的 list，或用追問 1 的 `defaultdict`。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：可以少寫「先建空 list」那兩行嗎？**

`collections.defaultdict(list)` 遇到沒看過的 key，會自動先放一個空的 list：

```python
from collections import defaultdict

def group_anagrams_default(words):
    groups = defaultdict(list)
    for w in words:
        groups["".join(sorted(w))].append(w)
    return list(groups.values())

print(group_anagrams_default(["eat", "tea", "tan", "ate", "nat", "bat"]))
```

<!-- output -->
```text
[['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
```
<!-- /output -->

**追問 2：排序當 key 和次數當 key，哪個比較好？**

單字很短的時候差不多，排序版比較好寫，面試先寫它。單字很長的時候，次數版每個單字是 O(k)，排序版是 O(k log k)；但次數版要先確定只有小寫字母（或改用 dict 計數，再轉成排好的 tuple）。

</details>
