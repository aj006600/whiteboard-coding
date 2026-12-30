# 第 4 章 字串題【常考】

| # | 題目 | 優先級 |
|---|---|---|
| 4.1 | [反轉字串與陣列](#41-反轉字串與陣列常考) | 【常考】 |
| 4.2 | [判斷回文](#42-判斷回文常考) | 【常考】 |
| 4.3 | [統計每個字元出現次數](#43-統計每個字元出現次數常考) | 【常考】 |
| 4.4 | [判斷兩個字串是否為相同字母重排](#44-判斷兩個字串是否為相同字母重排常考) | 【常考】 |
| 4.5 | [找第一個不重複的字元](#45-找第一個不重複的字元常考) | 【常考】 |
| 4.6 | [反轉句子裡的單字順序](#46-反轉句子裡的單字順序常考) | 【常考】 |
| 4.7 | [字串壓縮](#47-字串壓縮加分) | 【加分】 |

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

<details>
<summary>思路</summary>

- **規律**：`left` 從頭、`right` 從尾，交換後往中間走，`left < right` 才繼續，只走一半。字串不能改，要先 `list(s)`，換完再 `"".join()`；list 可以原地換，不用回傳。
- **用內建**：`s[::-1]` 字串、list 都能用，產生新的；`nums.reverse()` 原地反轉，回傳 `None`。
- **最常見的錯**：直接在字串上交換會 `TypeError`；陣列版跑完整個 list，前半換過去、後半又換回來，等於沒反轉。

</details>

<details>
<summary>解法</summary>

**字串：左右指標交換**（O(n) 時間、O(n) 空間）

```python
def reverse_two_pointers(s):
    chars = list(s)
    left, right = 0, len(chars) - 1
    while left < right:
        chars[left], chars[right] = chars[right], chars[left]
        left += 1
        right -= 1
    return "".join(chars)

print(reverse_two_pointers("hello"), repr(reverse_two_pointers("")))
```

<!-- output -->
```text
olleh ''
```
<!-- /output -->

**陣列：原地，左右交換**（O(n) 時間、O(1) 空間）

```python
def reverse_array_in_place(nums):
    left, right = 0, len(nums) - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1

nums = [1, 2, 3, 4, 5]
print(reverse_array_in_place(nums), nums)
```

<!-- output -->
```text
None [5, 4, 3, 2, 1]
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

<details>
<summary>思路</summary>

- **規律**：`left` 從頭、`right` 從尾，一樣就往中間走，一有不一樣就回傳 False，全部比完才回傳 True。不用建新字串，O(1) 空間。
- **用內建**：`s == s[::-1]`，好寫，但多用 O(n) 空間。
- **先問**：大小寫、空白、標點要不要管？LeetCode 125 是忽略大小寫、只看英文字母和數字，比較前要跳過其他字元。
- **最常見的錯**：迴圈裡第一組一樣就回傳 True；`return True` 要放在迴圈外面。

</details>

<details>
<summary>解法</summary>

**解法：左右指標**（O(n) 時間、O(1) 空間）

```python
def is_palindrome_two_pointers(s):
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

print([is_palindrome_two_pointers(s) for s in ("racecar", "abba", "abc", "Aba", "")])
```

<!-- output -->
```text
[True, True, False, False, True]
```
<!-- /output -->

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

變化題：計算字串裡母音（a、e、i、o、u，大小寫都算）的個數。

<details>
<summary>思路</summary>

- **規律**：dict 當「字元 → 次數」的表，每個字元 `counts[ch] = counts.get(ch, 0) + 1`；`get(ch, 0)` 讓第一次看到的字元從 0 開始。
- **用內建**：`collections.Counter(s)`，`most_common(1)` 直接拿出現最多的。
- **變化題**：數母音，就是只數 `ch in "aeiouAEIOU"` 的字元。
- **最常見的錯**：直接 `counts[ch] += 1`，第一次看到的字元會 `KeyError`；每個字元都用 `s.count(ch)` 重新數，變成 O(n²)。

</details>

<details>
<summary>解法</summary>

**解法：用 dict 數**（O(n) 時間、O(k) 空間，k 是不同字元的個數）

```python
def char_count_dict(s):
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    return counts

print(char_count_dict("banana"), char_count_dict(""))
```

<!-- output -->
```text
{'b': 1, 'a': 3, 'n': 2} {}
```
<!-- /output -->

</details>

<details>
<summary>變化題</summary>

**變化題：計算母音個數**（O(n) 時間、O(1) 空間）

```python
def count_vowels_loop(s):
    count = 0
    for ch in s:
        if ch in "aeiouAEIOU":
            count += 1
    return count

print(count_vowels_loop("Hello World"), count_vowels_loop("rhythm"), count_vowels_loop(""))
```

<!-- output -->
```text
3 0 0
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

變化題：把一串單字裡互為 anagram 的分在同一組（LeetCode 49）。

<details>
<summary>思路</summary>

- **規律**：兩個字串排序後相等，就是 anagram，O(n log n)。用 dict 計數更快：`a` 的字元加上去，`b` 的字元扣回來，O(n)。
- **變化題**：同一組的單字排序後都一樣，拿 `"".join(sorted(w))` 當 dict 的 key，value 放這組的單字。
- **最常見的錯**：只比 set，`"aab"` 和 `"abb"` 會被當成一樣，個數的資訊不見了；計數版忘了先比長度。

</details>

<details>
<summary>解法</summary>

**解法一：排序後比較**（O(n log n) 時間、O(n) 空間）

```python
def is_anagram_sorted(a, b):
    return sorted(a) == sorted(b)

print(is_anagram_sorted("listen", "silent"), is_anagram_sorted("rat", "car"), is_anagram_sorted("aab", "abb"))
```

<!-- output -->
```text
True False False
```
<!-- /output -->

**解法二：計數後扣回去**（O(n) 時間、O(k) 空間，k 是不同字元的個數）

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

print(is_anagram_count("listen", "silent"), is_anagram_count("rat", "car"), is_anagram_count("aab", "abb"))
```

<!-- output -->
```text
True False False
```
<!-- /output -->

</details>

<details>
<summary>變化題</summary>

**變化題：字母重排分組**（O(n k log k) 時間、O(nk) 空間，n 個單字、每個最長 k 個字母）

```python
def group_anagrams_sorted(words):
    groups = {}
    for w in words:
        key = "".join(sorted(w))
        if key not in groups:
            groups[key] = []
        groups[key].append(w)
    return list(groups.values())

print(group_anagrams_sorted(["eat", "tea", "tan", "ate", "nat", "bat"]))
```

<!-- output -->
```text
[['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
```
<!-- /output -->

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

<details>
<summary>思路</summary>

- **規律**：分兩遍。第一遍用 dict 數每個字元的次數；第二遍照原字串的順序走，第一個次數是 1 的就是答案。兩遍都是 O(n)。
- **直覺解**：每個字元都 `s.count(ch)`，每次都掃整串，O(n²)。
- **最常見的錯**：第一遍邊數邊回傳，還沒看完整串不能下結論；第二遍照字母順序找或走 set，就不是原字串的順序了。

</details>

<details>
<summary>解法</summary>

**解法一：每個字元都去數**（O(n²) 時間、O(1) 空間）

```python
def first_unique_brute(s):
    for ch in s:
        if s.count(ch) == 1:
            return ch
    return None

print(first_unique_brute("leetcode"), first_unique_brute("loveleetcode"), first_unique_brute("aabb"))
```

<!-- output -->
```text
l v None
```
<!-- /output -->

**解法二：先計數，再照順序找**（O(n) 時間、O(k) 空間，k 是不同字元的個數）

```python
def first_unique_count(s):
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in s:
        if counts[ch] == 1:
            return ch
    return None

print(first_unique_count("leetcode"), first_unique_count("loveleetcode"), first_unique_count("aabb"))
```

<!-- output -->
```text
l v None
```
<!-- /output -->

</details>

---

## 4.6 反轉句子裡的單字順序【常考】

<!-- solution: ch04_06_reverse_words -->

> 練習：[`practice/ch04_06_reverse_words.py`](practice/ch04_06_reverse_words.py) · 自我檢查：`python3 scripts/check.py ch04_06`

### 題目

把句子裡的單字順序反過來（單字本身不反轉）。單字之間可能有好幾個空白，前後也可能有空白；回傳的句子單字之間只留一個空白，前後不留空白。（LeetCode 151）

| 輸入 | 輸出 |
|---|---|
| `"the sky is blue"` | `"blue is sky the"` |
| `"  hello world  "` | `"world hello"` |
| `"a good   example"` | `"example good a"` |
| `""` | `""` |

<details>
<summary>思路</summary>

- **規律**：`s.split()` 不給參數，會用連續的空白來切，還會去掉前後空白；切完 `[::-1]` 反轉，再 `" ".join()` 接回去。
- **不准用 `split` 時**：自己掃字元，用 `word` 收集目前的單字，遇到空白就放進 list；迴圈結束後，最後一個單字要再放一次。
- **最常見的錯**：用 `split(" ")`，連續空白會切出空字串；直接 `s[::-1]` 連單字裡的字母都反過來了。

</details>

<details>
<summary>解法</summary>

**解法：`split` 再反轉**（O(n) 時間、O(n) 空間）

```python
def reverse_words_builtin(s):
    return " ".join(s.split()[::-1])

print(repr(reverse_words_builtin("the sky is blue")), repr(reverse_words_builtin("  hello world  ")))
```

<!-- output -->
```text
'blue is sky the' 'world hello'
```
<!-- /output -->

</details>

---

## 4.7 字串壓縮【加分】

<!-- solution: ch04_07_compress_string -->

> 練習：[`practice/ch04_07_compress_string.py`](practice/ch04_07_compress_string.py) · 自我檢查：`python3 scripts/check.py ch04_07`

### 題目

把連續重複的字元寫成「字元 + 連續的個數」。

| 輸入 | 輸出 |
|---|---|
| `"aaabb"` | `"a3b2"` |
| `"aabcccccaaa"` | `"a2b1c5a3"` |
| `"abc"` | `"a1b1c1"` |
| `""` | `""` |

<details>
<summary>思路</summary>

- **規律**：記住目前這段的字元 `current` 和個數 `count`；下一個字元一樣就 `count += 1`，不一樣就接上 `current + str(count)`，再換成新的字元。
- **別忘了**：迴圈結束時最後一段還沒接上，要在迴圈外面再補一次；空字串先擋掉。
- **更快**：結果先放進 list，最後 `"".join()`，避免 `+=` 一直複製字串。
- **最常見的錯**：用 `Counter` 數，那是整串的總數，不管是不是連續（`"aabaa"` 會變成 `a4b1`，正確是 `a2b1a2`）。

</details>

<details>
<summary>解法</summary>

**解法：跟目前這段的字元比**（最壞 O(n²) 時間、O(n) 空間）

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

print(compress_concat("aabcccccaaa"), compress_concat("abc"), repr(compress_concat("")))
```

<!-- output -->
```text
a2b1c5a3 a1b1c1 ''
```
<!-- /output -->

</details>
