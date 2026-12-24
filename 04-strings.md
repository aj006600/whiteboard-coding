# 第 4 章 字串題【常考】

| # | 題目 | 優先級 |
|---|---|---|
| 4.1 | [反轉字串與陣列](#41-反轉字串與陣列常考) | 【常考】 |
| 4.2 | [判斷回文](#42-判斷回文常考) | 【常考】 |
| 4.3 | [統計每個字元出現次數](#43-統計每個字元出現次數常考) | 【常考】 |
| 4.4 | [判斷兩個字串是否為相同字母重排](#44-判斷兩個字串是否為相同字母重排常考) | 【常考】 |
| 4.5 | [找第一個不重複的字元](#45-找第一個不重複的字元常考) | 【常考】 |
| 4.6 | [計算母音個數](#46-計算母音個數常考) | 【常考】 |
| 4.7 | [反轉句子裡的單字順序](#47-反轉句子裡的單字順序常考) | 【常考】 |
| 4.8 | [字母重排分組](#48-字母重排分組常考) | 【常考】 |
| 4.9 | [字串壓縮](#49-字串壓縮加分) | 【加分】 |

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
<summary>解法</summary>

**字串，用內建**（面試官沒禁止時；O(n) 時間、O(n) 空間）

```python
def reverse_builtin(s):
    return s[::-1]
```

**字串，解法一：從後往前接**（最直覺；最壞 O(n²) 時間、O(n) 空間）

```python
def reverse_loop(s):
    result = ""
    for i in range(len(s) - 1, -1, -1):
        result += s[i]
    return result
```

**字串，解法二：左右指標交換**（不用內建、也不靠 `+=`；O(n) 時間、O(n) 空間）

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

**陣列，不用內建：原地，左右交換**（O(n) 時間、O(1) 空間）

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
<summary>解法</summary>

**用內建：跟反轉後的自己比**（O(n) 時間、O(n) 空間）

```python
def is_palindrome_builtin(s):
    return s == s[::-1]
```

**解法一：左右指標**（O(n) 時間、O(1) 空間）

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

<details>
<summary>解法</summary>

**用內建：`Counter`**（O(n) 時間、O(k) 空間，k 是不同字元的個數）

```python
from collections import Counter


def char_count_counter(s):
    return dict(Counter(s))
```

**解法一：自己用 dict 數**（O(n) 時間、O(k) 空間）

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

<details>
<summary>解法</summary>

**解法一：排序後比較**（O(n log n) 時間、O(n) 空間）

```python
def is_anagram_sorted(a, b):
    return sorted(a) == sorted(b)
```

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
<summary>解法</summary>

**解法一：每個字元都去數**（O(n²) 時間、O(1) 空間）

```python
def first_unique_brute(s):
    for ch in s:
        if s.count(ch) == 1:
            return ch
    return None
```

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

<details>
<summary>解法</summary>

**解法一：一個一個字元檢查**（O(n) 時間、O(1) 空間）

```python
def count_vowels_loop(s):
    count = 0
    for ch in s:
        if ch in "aeiouAEIOU":
            count += 1
    return count
```

**用內建：轉小寫 + `sum`**（O(n) 時間、O(1) 空間）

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

<details>
<summary>解法</summary>

**用內建**（O(n) 時間、O(n) 空間）

```python
def reverse_words_builtin(s):
    return " ".join(s.split()[::-1])
```

**解法一：自己掃字元切單字**（O(n) 時間、O(n) 空間）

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

</details>

---

## 4.8 字母重排分組【常考】

<!-- solution: ch04_08_group_anagrams -->

> 練習：[`practice/ch04_08_group_anagrams.py`](practice/ch04_08_group_anagrams.py) · 自我檢查：`python3 scripts/check.py ch04_08`

### 題目

給一串只有小寫英文字母的單字，把互為 anagram 的單字分在同一組（判斷 anagram 見 [4.4](#44-判斷兩個字串是否為相同字母重排常考)）。組的順序照「這組第一個單字出現的位置」，組內照原本的順序。（LeetCode 49）

| 輸入 | 輸出 |
|---|---|
| `["eat", "tea", "tan", "ate", "nat", "bat"]` | `[["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]` |
| `[""]` | `[[""]]` |
| `[]` | `[]` |

<details>
<summary>解法</summary>

**最直覺：跟已經有的組一個一個比**（最壞 O(n² k log k) 時間、O(nk) 空間，n 個單字、每個最長 k 個字母）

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

**解法一：排序後的字串當 dict 的 key**（面試的主解；O(n k log k) 時間、O(nk) 空間）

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

**解法二：26 個字母的次數當 key**（O(nk) 時間、O(nk) 空間）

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

</details>

---

## 4.9 字串壓縮【加分】

<!-- solution: ch04_09_compress_string -->

> 練習：[`practice/ch04_09_compress_string.py`](practice/ch04_09_compress_string.py) · 自我檢查：`python3 scripts/check.py ch04_09`

### 題目

把連續重複的字元寫成「字元 + 連續的個數」。

| 輸入 | 輸出 |
|---|---|
| `"aaabb"` | `"a3b2"` |
| `"aabcccccaaa"` | `"a2b1c5a3"` |
| `"abc"` | `"a1b1c1"` |
| `""` | `""` |

<details>
<summary>解法</summary>

**解法一：跟目前這段的字元比**（最壞 O(n²) 時間、O(n) 空間）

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

**解法二：找出每一段的頭和尾**（O(n) 時間、O(n) 空間）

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

</details>
