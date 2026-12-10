# 第 8 章 常用的資料結構手法【常考】

> **一句話重點**：看到「出現幾次」想 **dict 計數**；看到「有沒有出現過、重複」想 **set**；看到「配對、後開的要先關」想 **stack**；看到「已排序、頭尾比較、原地修改」想 **雙指標**。四個手法做的都是同一件事：把「兩層迴圈一個一個比」的 O(n²)，換成「走一次就好」的 O(n)。

前面幾章的題目，很多「改進版」其實都是這四招。這章把它們整理成「看到什麼字眼 → 用哪一招」，面試卡住時可以拿來對照。

| # | 手法 | 看到這些字眼 | 一句話 |
|---|---|---|---|
| 8.1 | [用字典計數](#81-用字典計數常考) | 出現幾次、頻率、最多、字母組成一樣 | `counts[x] = counts.get(x, 0) + 1`，走一次就數完 |
| 8.2 | [用集合判斷有沒有出現過](#82-用集合判斷有沒有出現過常考) | 有沒有出現過、重複、去重、缺少哪個 | `x in set` 是 O(1)，`x in list` 是 O(n) |
| 8.3 | [用堆疊解括號配對](#83-用堆疊解括號配對常考) | 括號、配對、後開的先關、復原上一步 | 左括號放進去，右括號檢查最上面那個是不是同一種 |
| 8.4 | [雙指標](#84-雙指標常考) | 已排序、頭尾、回文、反轉、原地、合併 | 兩個 index 一起走，每一步至少有一個往前，總共 O(n) |

---

## 8.1 用字典計數【常考】

### 這個手法是什麼

dict 的 **key 是東西、value 是它出現的次數**。走過一次資料，每看到一個就把它的次數加 1：

```python
counts = {}
for word in ["apple", "bee", "apple", "cat", "bee", "apple"]:
    counts[word] = counts.get(word, 0) + 1
print(counts)
```

<!-- output -->
```text
{'apple': 3, 'bee': 2, 'cat': 1}
```
<!-- /output -->

`counts.get(word, 0)`：有這個 key 就拿它的值，沒有就當成 0。這一行同時處理了「第一次看到」和「之前看過」兩種情況。

內建的 `collections.Counter` 做的是同一件事（面試時先問能不能用）：

```python
from collections import Counter

counts = Counter(["apple", "bee", "apple", "cat", "bee", "apple"])
print(counts)
print(counts.most_common(1), counts["dog"])
```

<!-- output -->
```text
Counter({'apple': 3, 'bee': 2, 'cat': 1})
[('apple', 3)] 0
```
<!-- /output -->

`Counter` 查不存在的 key 會回傳 0，不會報錯；`most_common(1)` 直接拿出現最多的那一個。

| 寫法 | 什麼時候用 |
|---|---|
| `counts[x] = counts.get(x, 0) + 1` | 面試最常用，不用 import，一行搞定 |
| `if x in counts: counts[x] += 1` / `else: counts[x] = 1` | 最白話，講解時好懂，但比較長 |
| `Counter(items)` | 可以用內建時最快，還有 `most_common` |

### 看到什麼題目該想到它

| 題目裡出現 | 想到 |
|---|---|
| 「出現幾次」「頻率」「統計」 | 直接計數 |
| 「出現最多 / 最少的」 | 先計數，再找次數最大的 key |
| 「兩個字串的字母組成一樣嗎」「重排」 | 一邊加、一邊扣，最後全部歸零 |
| 「第一個只出現一次的」 | 先整串計數，再照原本順序找次數是 1 的 |
| 「找另一半」「之前有沒有看過某個值、它在哪」 | dict 存「值 → index」（不是次數，但一樣是 dict 查表） |

### 前面用到的題目

| 題目 | 怎麼用 dict |
|---|---|
| [5.3 統計每個字元出現次數](05-strings.md#53-統計每個字元出現次數常考) | `char_count_dict`：最原始的計數 |
| [5.4 判斷兩個字串是否為相同字母重排](05-strings.md#54-判斷兩個字串是否為相同字母重排常考) | `is_anagram_count`：用第一個字串加、第二個字串扣 |
| [5.5 找第一個不重複的字元](05-strings.md#55-找第一個不重複的字元常考) | `first_unique_count`：先數完，第二次走訪找次數是 1 的 |
| [6.8 找出現最多次的元素](06-arrays.md#68-找出現最多次的元素常考) | `most_frequent_dict`：數完再找最大的次數 |
| [6.4 兩數之和](06-arrays.md#64-兩數之和常考) | `two_sum_dict`：dict 存「看過的數字 → index」，查 `target - x` 在不在 |
| [3.1 爬樓梯](03-recursion.md#31-爬樓梯必考) | `climb_memo`：dict 當備忘錄，存「n → 答案」 |

### 常見的坑

**坑 1：直接 `+= 1`，第一次看到的 key 還不存在**

<!-- verify: error KeyError -->

```python
counts = {}
for word in ["apple", "bee", "apple"]:
    counts[word] += 1
print(counts)
```

<!-- output -->
```text
KeyError: 'apple'
```
<!-- /output -->

`counts[word] += 1` 要先讀出 `counts[word]`，第一次看到 `"apple"` 時還沒有這個 key。用 `get(word, 0)`、先判斷 `in`，或用 `Counter` / `defaultdict(int)`。

**坑 2：用 `max(counts)` 找出現最多的**

```python
counts = {"apple": 3, "bee": 2, "cat": 1}
print(max(counts))
print(max(counts, key=counts.get))
```

<!-- output -->
```text
cat
apple
```
<!-- /output -->

對 dict 用 `max` 比的是 **key**（字串照字母順序，`"cat"` 最大），不是次數。要比次數得加 `key=counts.get`，或自己走一次 `items()` 找。

### 一句話怎麼講

「我用一個 dict 記每個元素出現的次數，走一次就數完，時間 O(n)，空間是不同元素的個數。」

---

## 8.2 用集合判斷有沒有出現過【常考】

### 這個手法是什麼

set 只記「有沒有」，不記次數也不記順序；換來的是**查詢很快**：`x in set` 平均 O(1)，`x in list` 要從頭比到尾，是 O(n)。邊走邊把看過的東西放進 set，就能馬上知道「這個之前出現過嗎」：

```python
def first_repeat(nums):
    seen = set()
    for x in nums:
        if x in seen:
            return x
        seen.add(x)
    return None

print(first_repeat([3, 1, 4, 1, 5]), first_repeat([1, 2, 3]))
```

<!-- output -->
```text
1 None
```
<!-- /output -->

如果把 `seen` 換成 list，答案一樣，但每次 `x in seen` 都要掃一遍，整體變成 O(n²)。

| 操作 | list | set |
|---|---|---|
| `x in 容器` | O(n) | O(1)（平均） |
| 加入 | `append`，O(1) | `add`，O(1) |
| 保留順序 | 會 | 不會 |
| 可以有重複 | 可以 | 不行（自動去重） |

兩個 set 之間還可以直接算交集、聯集、差集：

```python
a = {1, 2, 3, 4}
b = {3, 4, 5}
print(a & b, a | b, a - b)
```

<!-- output -->
```text
{3, 4} {1, 2, 3, 4, 5} {1, 2}
```
<!-- /output -->

### 看到什麼題目該想到它

| 題目裡出現 | 想到 |
|---|---|
| 「有沒有重複」「第一個重複的」 | 邊走邊查 `seen` |
| 「去除重複」 | `seen` 決定要不要放進答案（要保留順序就不能直接 `set(nums)`） |
| 「1 到 n 缺了哪一個」 | 全部放進 set，再從 1 數到 n 看誰不在 |
| 「兩個 list 共同的元素」 | 交集 `a & b` |
| 「某些位置不能走」「黑名單」 | 把禁止的放進 set，每一步查一下 |

### 前面用到的題目

| 題目 | 怎麼用 set |
|---|---|
| [6.3 去除重複但保留順序](06-arrays.md#63-去除重複但保留順序常考) | `dedupe_set`：`seen` 記看過的，第一次看到才放進答案 |
| [6.6 找出缺少的數字](06-arrays.md#66-找出缺少的數字常考) | `missing_set`：`set(nums)` 之後從 1 數到 n |
| [6.2 找第二大的數](06-arrays.md#62-找第二大的數常考) | `second_largest_sort`：先 `set(nums)` 去掉重複，再排序 |
| [3.1 爬樓梯](03-recursion.md#31-爬樓梯必考) 的變化 2 | 壞掉的階放進 `broken` set，`i in broken` 是 O(1) |
| [6.4 兩數之和](06-arrays.md#64-兩數之和常考) | 只要知道「另一半有沒有出現過」用 set 就夠；題目要回傳 index，所以改用 dict 存位置 |

### 常見的坑

**坑 1：用 `set()` 去重，順序跑掉了**

```python
nums = [3, 1, 3, 2]
print(list(set(nums)))
```

<!-- output -->
```text
[1, 2, 3]
```
<!-- /output -->

原本的順序是 3、1、2，set 之後變了。set 本身沒有順序（小整數剛好會照大小排，字串則是每次執行都可能不一樣），題目要「保留順序」時要用 `seen` + 結果 list，或 `dict.fromkeys(nums)`。

**坑 2：`{}` 是空 dict，不是空 set**

```python
print(type({}), type(set()))
```

<!-- output -->
```text
<class 'dict'> <class 'set'>
```
<!-- /output -->

**坑 3：list 不能放進 set**

<!-- verify: error TypeError -->

```python
seen = set()
seen.add((1, 2))
print(seen)
seen.add([1, 2])
```

<!-- output -->
```text
{(1, 2)}
TypeError: unhashable type: 'list'
```
<!-- /output -->

set 和 dict 的 key 都要是**不可變**的（可以 hash）。要記「看過這一組」時，把 list 轉成 tuple。

### 一句話怎麼講

「我用一個 set 記看過的元素，查詢是 O(1)，所以整體走一次是 O(n)；如果用 list 查，每次要 O(n)，整體會變成 O(n²)。」

---

## 8.3 用堆疊解括號配對【常考】

<!-- solution: ch08_03_valid_parentheses -->

> 練習：[`practice/ch08_03_valid_parentheses.py`](practice/ch08_03_valid_parentheses.py) · 自我檢查：`python3 scripts/check.py ch08_03`

### 1. 題目

字串 `s` 只包含 `()[]{}` 這六種字元，判斷括號是不是正確配對：每個左括號都要被**同種類**的右括號關起來，而且**後開的要先關**。（LeetCode 20）

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `"()"` | `True` | |
| `"()[]{}"` | `True` | 一組一組並排 |
| `"([]{})"` | `True` | 巢狀 |
| `"([)]"` | `False` | `[` 還沒關，`)` 就來了 |
| `"(]"` | `False` | 種類不對 |
| `""` | `True` | 空字串 |

### 2. 開口先確認

**容易看錯的地方**

- **數量對不代表配對對**：`"([)]"` 每種括號都是一左一右，但順序交錯，是 False。所以不能只數數量。
- 右括號出現時，要檢查的是**最近一個還沒關的**左括號，不是第一個。

**該反問的邊界**

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 只有一種括號，還是三種？ | 只有 `()` 時用計數器就夠 | 三種 |
| 字串裡會有括號以外的字元嗎？ | 有的話要跳過（追問 1） | 只有括號 |
| 空字串算 True 嗎？ | 邊界 | True |

### 3. 小數字手算

**只有 `()` 一種括號時**：數「目前還有幾個左括號沒關」就好。讀到 `(` 加 1、讀到 `)` 減 1；中途變成負數（右括號比左括號多）就錯，最後要剛好是 0。

<!-- gen: table((["字串", "每讀一個字元後的計數", "結果"], [[t, [sum(1 if c == "(" else -1 for c in t[:k + 1]) for k in range(len(t))], is_valid_counter(t)] for t in ["(())", "()()", "(()", ")("]])) -->

| 字串 | 每讀一個字元後的計數 | 結果 |
|---|---|---|
| (()) | [1, 2, 1, 0] | True |
| ()() | [1, 0, 1, 0] | True |
| (() | [1, 2, 1] | False |
| )( | [-1, 0] | False |

<!-- /gen -->

`"(()"` 最後剩 1，有一個沒關；`")("` 第一步就變 -1，右括號出現時沒有左括號可以配。

**三種括號時**：計數器不夠了。用一疊盤子來想：讀到左括號就放一個盤子在最上面；讀到右括號就拿走最上面那個，看是不是同一種。讀 `"([)]"` 時，每讀到一個字元之前，盤子（`stack`）長這樣：

<!-- gen: trace(is_valid_stack("([)]"), show=["ch", "stack"], lines=["for ch in s:", "return False"]) -->

| 步驟 | 行 | 這一行 | 結果 | ch | stack |
|---|---|---|---|---|---|
| 1 | 4 | `for ch in s:` |  | '(' | [] |
| 2 | 4 | `for ch in s:` |  | '[' | ['('] |
| 3 | 4 | `for ch in s:` |  | ')' | ['(', '['] |
| 4 | 7 | `return False` | False | ')' | ['('] |

<!-- /gen -->

讀到 `)` 時最上面是 `[`，種類不對，直接回傳 False。換成正確的 `"([])"`：

<!-- gen: trace(is_valid_stack("([])"), show=["ch", "stack"], lines=["for ch in s:", "return not stack"]) -->

| 步驟 | 行 | 這一行 | 結果 | ch | stack |
|---|---|---|---|---|---|
| 1 | 4 | `for ch in s:` |  | '(' | [] |
| 2 | 4 | `for ch in s:` |  | '[' | ['('] |
| 3 | 4 | `for ch in s:` |  | ']' | ['(', '['] |
| 4 | 4 | `for ch in s:` |  | ')' | ['('] |
| 5 | 4 | `for ch in s:` | 迴圈結束 | ')' | [] |
| 6 | 10 | `return not stack` | True | ')' | [] |

<!-- /gen -->

每個右括號都剛好配到最上面的左括號，最後盤子全部拿完，回傳 True。

### 4. 規律與做法

「後開的先關」就是**後進先出（LIFO）**，正好是 stack 的特性。Python 用 list 當 stack：`append` 放到最上面、`pop()` 拿走最上面。

- 讀到左括號：`append` 進 stack。
- 讀到右括號：stack 是空的（沒有可以配的）→ False；`pop()` 出來的不是對應的左括號 → False。
- 全部讀完：stack 要是空的，不然代表有左括號沒關。
- 用一個 dict `pairs` 記「右括號 → 對應的左括號」，比寫一串 `if` 乾淨。

### 5. 程式

**解法一（直覺，只能處理圓括號）：計數器**

```python
def is_valid_counter(s):
    count = 0
    for ch in s:
        if ch == "(":
            count += 1
        elif ch == ")":
            count -= 1
            if count < 0:
                return False
    return count == 0
```

**解法二：堆疊**（三種括號都能處理）

```python
def is_valid_stack(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack
```

- `if not stack or stack.pop() != pairs[ch]`：`or` 是短路運算，stack 空的時候前半就成立，**不會執行後面的 `pop()`**，所以不會對空 list `pop`。
- 最後 `return not stack`：空 list 是 False，`not` 之後是 True。

```python
for s in ["()", "()[]{}", "([]{})", "([)]", "(]", "((", "", "]"]:
    print(repr(s), is_valid_stack(s))
print(is_valid_counter("(())"), is_valid_counter("(()"), is_valid_counter(")("))
```

<!-- output -->
```text
'()' True
'()[]{}' True
'([]{})' True
'([)]' False
'(]' False
'((' False
'' True
']' False
True False False
```
<!-- /output -->

### 6. 逐行追蹤

`is_valid_stack("([]{})")`。「結果」欄是條件判斷的真假：

<!-- gen: trace(is_valid_stack("([]{})"), show=["ch", "stack"]) -->

| 步驟 | 行 | 這一行 | 結果 | ch | stack |
|---|---|---|---|---|---|
| 1 | 2 | `pairs = {")": "(", "]": "[", "}": "{"}` |  |  |  |
| 2 | 3 | `stack = []` |  |  | [] |
| 3 | 4 | `for ch in s:` |  | '(' | [] |
| 4 | 5 | `if ch in pairs:` | False | '(' | [] |
| 5 | 9 | `stack.append(ch)` |  | '(' | ['('] |
| 6 | 4 | `for ch in s:` |  | '[' | ['('] |
| 7 | 5 | `if ch in pairs:` | False | '[' | ['('] |
| 8 | 9 | `stack.append(ch)` |  | '[' | ['(', '['] |
| 9 | 4 | `for ch in s:` |  | ']' | ['(', '['] |
| 10 | 5 | `if ch in pairs:` | True | ']' | ['(', '['] |
| 11 | 6 | `if not stack or stack.pop() != pairs[ch]:` | False | ']' | ['('] |
| 12 | 4 | `for ch in s:` |  | '{' | ['('] |
| 13 | 5 | `if ch in pairs:` | False | '{' | ['('] |
| 14 | 9 | `stack.append(ch)` |  | '{' | ['(', '{'] |
| 15 | 4 | `for ch in s:` |  | '}' | ['(', '{'] |
| 16 | 5 | `if ch in pairs:` | True | '}' | ['(', '{'] |
| 17 | 6 | `if not stack or stack.pop() != pairs[ch]:` | False | '}' | ['('] |
| 18 | 4 | `for ch in s:` |  | ')' | ['('] |
| 19 | 5 | `if ch in pairs:` | True | ')' | ['('] |
| 20 | 6 | `if not stack or stack.pop() != pairs[ch]:` | False | ')' | [] |
| 21 | 4 | `for ch in s:` | 迴圈結束 | ')' | [] |
| 22 | 10 | `return not stack` | True | ')' | [] |

<!-- /gen -->

注意「行」是 6 的那幾列（`if not stack or stack.pop() != pairs[ch]:`）：結果是 False 代表配對成功、繼續往下讀；條件裡的 `pop()` 已經執行了，所以同一列的 `stack` 已經少了最上面那一個。

### 7. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 計數器（只有 `()`） | O(n) | O(1) |
| 堆疊 | O(n)（每個字元 push、pop 各最多一次） | O(n)（全部都是左括號時） |

**一句話怎麼講**：「每個字元只會進出 stack 各一次，時間 O(n)；最壞全部是左括號，stack 要存 n 個，空間 O(n)。」

### 8. 常見錯誤

**錯誤 1：最後忘了檢查 stack 是不是空的**

```python
def is_valid_no_final_check(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return True

print(is_valid_no_final_check("(("), is_valid_stack("(("))
```

<!-- output -->
```text
True False
```
<!-- /output -->

只有左括號時，迴圈裡完全沒有回傳 False 的機會。最後一定要確認全部都關起來了。

**錯誤 2：沒檢查 stack 是空的就 `pop()`**

<!-- verify: error IndexError -->

```python
def is_valid_pop_empty(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs:
            if stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack

print(is_valid_pop_empty("()"))
print(is_valid_pop_empty(")"))
```

<!-- output -->
```text
True
IndexError: pop from empty list
```
<!-- /output -->

字串以右括號開頭時，stack 還是空的。測試一定要有 `")"`、`"]"` 這種邊界。

**錯誤 3：三種括號各自用計數器**

```python
def is_valid_three_counters(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    counts = {"(": 0, "[": 0, "{": 0}
    for ch in s:
        if ch in pairs:
            counts[pairs[ch]] -= 1
            if counts[pairs[ch]] < 0:
                return False
        else:
            counts[ch] += 1
    return counts["("] == 0 and counts["["] == 0 and counts["{"] == 0

print(is_valid_three_counters("([)]"), is_valid_stack("([)]"))
```

<!-- output -->
```text
True False
```
<!-- /output -->

計數器只知道「數量」，不知道「順序」。`"([)]"` 每種都一左一右，計數器說 True，其實是錯的。

### 9. 追問與變化題

**追問 1：字串裡有其他字元，例如 `"f(a[0]) + {b}"`？**

<details>
<summary>答案</summary>

只處理括號，其他字元跳過：左括號另外用一個集合判斷，不能再用 `else` 把所有字元都 `append`。

```python
def is_valid_with_text(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack

print(is_valid_with_text("f(a[0]) + {b}"), is_valid_with_text("f(a[0)]"))
```

<!-- output -->
```text
True False
```
<!-- /output -->

</details>

**追問 2：只有 `()`，最少要補幾個括號才會配對正確？**（LeetCode 921）

<details>
<summary>答案</summary>

計數器的延伸：遇到多出來的 `)`（沒有左括號可以配）就記一次「要補一個 `(`」；最後還沒關的 `(` 每個也要補一個 `)`。

```python
def min_add_to_make_valid(s):
    open_count = 0
    need = 0
    for ch in s:
        if ch == "(":
            open_count += 1
        elif open_count > 0:
            open_count -= 1
        else:
            need += 1
    return need + open_count

print(min_add_to_make_valid("())"), min_add_to_make_valid("((("), min_add_to_make_valid("()))(("))
```

<!-- output -->
```text
1 3 4
```
<!-- /output -->

</details>

**追問 3：可以一直把 `"()"`、`"[]"`、`"{}"` 刪掉，看最後是不是空字串嗎？**

<details>
<summary>答案</summary>

可以，答案是對的：

```python
def is_valid_replace(s):
    while "()" in s or "[]" in s or "{}" in s:
        s = s.replace("()", "").replace("[]", "").replace("{}", "")
    return s == ""

print(is_valid_replace("([]{})"), is_valid_replace("([)]"))
```

<!-- output -->
```text
True False
```
<!-- /output -->

但每一輪 `replace` 要 O(n)，最壞要刪 n/2 輪（例如很深的巢狀），整體 O(n²)。面試可以當成第一個想法講出來，再改成 stack 的 O(n)。

</details>

### 10. 開場三句

我先確認字串裡只有三種括號、空字串算對，對嗎？因為後開的括號要先關，所以我會用一個堆疊，讀到左括號就放進去，讀到右括號就拿出最上面那一個，檢查是不是同一種，堆疊是空的或種類不對就回傳錯。全部讀完之後還要確認堆疊是空的，不然代表有左括號沒有被關起來，這樣時間是 O(n)，空間最壞也是 O(n)。

---

## 8.4 雙指標【常考】

### 這個手法是什麼

用**兩個 index** 一起在資料上移動，每一步至少有一個往前走，所以總共最多走 n 步，O(n)。它通常是用來取代「兩層迴圈把每一對都試一次」的 O(n²)。

常見的有四種形狀：

| 形狀 | 怎麼走 | 例子 |
|---|---|---|
| 左右夾擠 | `left` 從頭、`right` 從尾，往中間靠 | 反轉、回文、已排序陣列找兩數和 |
| 同向快慢 | `fast` 往前掃，`slow` 停在「下一個要放的位置」 | 把零移到最後、原地去重 |
| 兩個序列各一個 | `i` 走 `a`、`j` 走 `b`，每次移動比較小的那邊 | 合併兩個已排序的陣列 |
| 搜尋範圍的兩端 | `lo`、`hi` 每次砍掉一半 | 二分搜尋 |

例子：**已排序**的陣列裡找兩個數，加起來等於 `target`。兩層迴圈要 O(n²)；左右夾擠只要 O(n)：

```python
def pair_with_sum(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return left, right
        if total < target:
            left += 1
        else:
            right -= 1
    return None

print(pair_with_sum([1, 3, 4, 6, 9], 10), pair_with_sum([1, 3, 4, 6, 9], 2))
```

<!-- output -->
```text
(0, 4) None
```
<!-- /output -->

為什麼可以這樣移：總和太小時，`right` 已經是最大的了，`left` 配任何數都不夠，只能把 `left` 往右換大一點的；太大時同理把 `right` 往左。**這個推理靠的是「已排序」**，沒排序就不能用。

### 看到什麼題目該想到它

| 題目裡出現 | 想到 |
|---|---|
| 「反轉」「回文」「頭尾比較」 | 左右夾擠 |
| 「已排序」「找兩個數」 | 左右夾擠（或二分搜尋） |
| 「原地修改」「不能開新陣列」「O(1) 額外空間」 | 同向快慢 |
| 「合併兩個已排序的」 | 兩個序列各一個指標 |
| 「連續的一段」「一段一段處理」 | 一個指著段的開頭、一個往右找段的結尾 |

### 前面用到的題目

| 題目 | 形狀 | 指標 |
|---|---|---|
| [5.1 反轉字串](05-strings.md#51-反轉字串常考) | 左右夾擠 | `reverse_two_pointers`：`left`、`right` 交換後往中間走 |
| [5.2 判斷回文](05-strings.md#52-判斷回文常考) | 左右夾擠 | `is_palindrome_two_pointers`：兩端字元不一樣就 False |
| [6.9 反轉陣列](06-arrays.md#69-反轉陣列常考) | 左右夾擠 | `reverse_array_in_place`：原地交換 |
| [6.7 把零移到最後](06-arrays.md#67-把零移到最後常考) | 同向快慢 | `move_zeros_in_place`：`slow` 是下一個非零要放的位置 |
| [6.5 合併兩個已排序的陣列](06-arrays.md#65-合併兩個已排序的陣列常考) | 兩個序列各一個 | `merge_two_pointers`：每次拿 `a[i]`、`b[j]` 比較小的 |
| [5.8 字串壓縮](05-strings.md#58-字串壓縮加分) | 一段一段 | `compress_list`：`i` 指著一段的開頭，`j` 找到這段的結尾 |
| [7.2 二分搜尋](07-search-sort.md#72-二分搜尋常考) | 搜尋範圍的兩端 | `lo`、`hi` 夾住還可能的範圍 |

### 常見的坑

**坑：左右夾擠寫成 `left <= right`**

```python
def pair_with_sum_le(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        total = nums[left] + nums[right]
        if total == target:
            return left, right
        if total < target:
            left += 1
        else:
            right -= 1
    return None

nums = [1, 3, 4, 6, 9]
print(pair_with_sum_le(nums, 8))
print([(i, j) for i in range(len(nums)) for j in range(i + 1, len(nums)) if nums[i] + nums[j] == 8])
```

<!-- output -->
```text
(2, 2)
[]
```
<!-- /output -->

第二行把每一對不同位置都試過，沒有任何一對加起來是 8，正確答案是 `None`。`left == right` 時兩個指標指向**同一個數字**，等於把 4 用了兩次（4 + 4 = 8）。找「兩個不同位置」用 `<`；反轉時用 `<` 也剛好，中間那一個不用跟自己交換。

### 一句話怎麼講

「我用兩個指標，一個從頭、一個從尾往中間走，每一步至少移動一個，所以總共 O(n)，而且不需要額外空間。」
