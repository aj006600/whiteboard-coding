# 第 11 章 加分題【加分】

| # | 題目 | 優先級 |
|---|---|---|
| 11.1 | [二元樹的走訪](#111-二元樹的走訪加分) | 【加分】 |
| 11.2 | [二元樹的最大深度和翻轉](#112-二元樹的最大深度和翻轉加分) | 【加分】 |
| 11.3 | [二元搜尋樹的搜尋和插入](#113-二元搜尋樹的搜尋和插入加分) | 【加分】 |
| 11.4 | [排列組合的遞迴](#114-排列組合的遞迴加分) | 【加分】 |
| 11.5 | [前 k 大的數](#115-前-k-大的數加分) | 【加分】 |
| 11.6 | [LRU cache](#116-lru-cache加分) | 【加分】 |
| 11.7 | [島嶼數量](#117-島嶼數量加分) | 【加分】 |
| 11.8 | [只出現一次的數字](#118-只出現一次的數字加分) | 【加分】 |
| 11.9 | [課程安排（拓撲排序）](#119-課程安排拓撲排序加分) | 【加分】 |
| 11.10 | [Trie（字首樹）](#1110-trie字首樹加分) | 【加分】 |
| 11.11 | [數 1 的個數（位元運算）](#1111-數-1-的個數位元運算加分) | 【加分】 |

---

## 11.1 二元樹的走訪【加分】

<!-- solution: ch11_01_tree_traversal -->

> 練習：[`practice/ch11_01_tree_traversal.py`](practice/ch11_01_tree_traversal.py) · 自我檢查：`python3 scripts/check.py ch11_01`

### 題目

給一棵二元樹的根節點 `root`，分別回傳前序、中序、後序、層序走訪的值。用這棵樹當例子：

```text
          1
        ┌─┴─┐
        2   3
      ┌─┴─┐
      4   5
```

| 走訪 | 規則 | 輸出 |
|---|---|---|
| 前序 preorder | 根 → 左 → 右 | `[1, 2, 4, 5, 3]` |
| 中序 inorder | 左 → 根 → 右 | `[4, 2, 5, 1, 3]` |
| 後序 postorder | 左 → 右 → 根 | `[4, 5, 2, 3, 1]` |
| 層序 level order | 一層一層、由左到右 | `[1, 2, 3, 4, 5]` |

空樹（`root` 是 `None`）都回傳 `[]`。節點的定義：

```python
class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```

<details>
<summary>解法</summary>

**前序、中序、後序：遞迴**（O(n) 時間、O(h) 空間，h 是樹高）

```python
def preorder(root):
    if root is None:
        return []
    return [root.val] + preorder(root.left) + preorder(root.right)
```

```python
def inorder(root):
    if root is None:
        return []
    return inorder(root.left) + [root.val] + inorder(root.right)
```

```python
def postorder(root):
    if root is None:
        return []
    return postorder(root.left) + postorder(root.right) + [root.val]
```

**對照：層序，用 queue**（O(n) 時間、O(w) 空間，w 是最寬那層的節點數）

```python
from collections import deque


def level_order(root):
    if root is None:
        return []
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        result.append(node.val)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return result
```

```python
root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
print(preorder(root), inorder(root), postorder(root), level_order(root))
print(preorder(None), level_order(None))
```

<!-- output -->
```text
[1, 2, 4, 5, 3] [4, 2, 5, 1, 3] [4, 5, 2, 3, 1] [1, 2, 3, 4, 5]
[] []
```
<!-- /output -->

</details>

---

## 11.2 二元樹的最大深度和翻轉【加分】

<!-- solution: ch11_02_tree_depth_invert -->

> 練習：[`practice/ch11_02_tree_depth_invert.py`](practice/ch11_02_tree_depth_invert.py) · 自我檢查：`python3 scripts/check.py ch11_02`

### 題目

給一棵二元樹的根節點 `root`，寫兩個函式：

| 函式 | 做什麼 |
|---|---|
| `max_depth(root)` | 回傳最大深度：從根走到最遠的葉子，路上有幾個節點（LeetCode 104） |
| `invert_tree(root)` | 把每個節點的左右小孩對調，回傳根節點（LeetCode 226） |

```text
          1                      1
        ┌─┴─┐    翻轉成        ┌─┴─┐
        2   3                  3   2
      ┌─┴─┐                      ┌─┴─┐
      4   5                      5   4
```

左邊這棵的最大深度是 3（1 → 2 → 4）。空樹的深度是 0，翻轉後還是 `None`。`TreeNode` 的定義見 [11.1](#111-二元樹的走訪加分)。

<details>
<summary>解法</summary>

**最大深度，解法一：遞迴**（面試的主解；O(n) 時間、O(h) 空間，h 是樹高）

```python
def max_depth(root):
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))
```

**最大深度，解法二：層序，數有幾層**（O(n) 時間、O(w) 空間，w 是最寬那層的節點數）

```python
from collections import deque


def max_depth_bfs(root):
    if root is None:
        return 0
    depth = 0
    queue = deque([root])
    while queue:
        depth += 1
        for _ in range(len(queue)):
            node = queue.popleft()
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    return depth
```

**翻轉：遞迴**（O(n) 時間、O(h) 空間）

```python
def invert_tree(root):
    if root is None:
        return None
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root
```

```python
root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
print(max_depth(root), max_depth_bfs(root), max_depth(None))
print(level_order(root))
print(level_order(invert_tree(root)))
print(invert_tree(None))
```

<!-- output -->
```text
3 3 0
[1, 2, 3, 4, 5]
[1, 3, 2, 5, 4]
None
```
<!-- /output -->

</details>

---

## 11.3 二元搜尋樹的搜尋和插入【加分】

<!-- solution: ch11_03_bst_search_insert -->

> 練習：[`practice/ch11_03_bst_search_insert.py`](practice/ch11_03_bst_search_insert.py) · 自我檢查：`python3 scripts/check.py ch11_03`

### 題目

二元搜尋樹（BST）：每個節點**左子樹的值都比它小、右子樹的值都比它大**。寫兩個函式：

| 函式 | 做什麼 |
|---|---|
| `search_bst(root, val)` | 回傳值等於 `val` 的節點（以它為根的子樹），找不到回傳 `None`（LeetCode 700） |
| `insert_bst(root, val)` | 把 `val` 放進樹裡、維持 BST 的規則，回傳根節點；`val` 原本不在樹裡（LeetCode 701） |

```text
          4
        ┌─┴─┐
        2   7
      ┌─┴─┐
      1   3
```

搜尋 2 回傳節點 2（它的子樹中序是 `[1, 2, 3]`）；搜尋 5 回傳 `None`；插入 5 之後，5 變成 7 的左小孩。

<details>
<summary>解法</summary>

**搜尋，解法一：遞迴**（O(h) 時間、O(h) 空間，h 是樹高）

```python
def search_bst(root, val):
    if root is None or root.val == val:
        return root
    if val < root.val:
        return search_bst(root.left, val)
    return search_bst(root.right, val)
```

**搜尋，解法二：迴圈**（面試的主解；O(h) 時間、O(1) 空間）

```python
def search_bst_iterative(root, val):
    node = root
    while node and node.val != val:
        node = node.left if val < node.val else node.right
    return node
```

**插入：遞迴**（O(h) 時間、O(h) 空間）

```python
def insert_bst(root, val):
    if root is None:
        return TreeNode(val)
    if val < root.val:
        root.left = insert_bst(root.left, val)
    else:
        root.right = insert_bst(root.right, val)
    return root
```

```python
root = None
for v in [4, 2, 7, 1, 3]:
    root = insert_bst(root, v)
print(inorder(root))
print(inorder(search_bst(root, 2)), search_bst_iterative(root, 7).val)
print(search_bst(root, 5), search_bst_iterative(root, 5))
insert_bst(root, 5)
print(inorder(root), root.right.left.val)
```

<!-- output -->
```text
[1, 2, 3, 4, 7]
[1, 2, 3] 7
None None
[1, 2, 3, 4, 5, 7] 5
```
<!-- /output -->

</details>

---

## 11.4 排列組合的遞迴【加分】

<!-- solution: ch11_04_permutations -->

> 練習：[`practice/ch11_04_permutations.py`](practice/ch11_04_permutations.py) · 自我檢查：`python3 scripts/check.py ch11_04`

### 題目

給一個沒有重複數字的 list，回傳所有排列（順序不同算不同）。

| 輸入 | 輸出 |
|---|---|
| `[1, 2, 3]` | `[[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]` |
| `[1]` | `[[1]]` |
| `[]` | `[[]]`（什麼都不放，也算一種排法） |

<details>
<summary>解法</summary>

**用內建：`itertools.permutations`**（O(n × n!) 時間）

```python
from itertools import permutations


def permutations_builtin(nums):
    return [list(p) for p in permutations(nums)]
```

**解法一：每次挑一個當第一個，剩下的遞迴**（O(n × n!) 時間、O(n) 額外 空間）

```python
def permutations_recursive(nums):
    if len(nums) <= 1:
        return [nums[:]]
    result = []
    for i in range(len(nums)):
        rest = nums[:i] + nums[i + 1:]
        for p in permutations_recursive(rest):
            result.append([nums[i]] + p)
    return result
```

**解法二：回溯**（O(n × n!) 時間、O(n) 額外 空間）

```python
def permutations_backtrack(nums):
    result = []
    path = []
    used = [False] * len(nums)

    def backtrack():
        if len(path) == len(nums):
            result.append(path[:])
            return
        for i in range(len(nums)):
            if used[i]:
                continue
            used[i] = True
            path.append(nums[i])
            backtrack()
            path.pop()
            used[i] = False

    backtrack()
    return result
```

```python
print(permutations_builtin([1, 2, 3]))
print(permutations_recursive([1, 2, 3]))
print(permutations_backtrack([1, 2, 3]))
print(permutations_recursive([]), permutations_backtrack([7]))
```

<!-- output -->
```text
[[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
[[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
[[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
[[]] [[7]]
```
<!-- /output -->

</details>

---

## 11.5 前 k 大的數【加分】

<!-- solution: ch11_05_top_k -->

> 練習：[`practice/ch11_05_top_k.py`](practice/ch11_05_top_k.py) · 自我檢查：`python3 scripts/check.py ch11_05`

### 題目

寫兩種函式：

| 函式 | 做什麼 | 例子 |
|---|---|---|
| `kth_largest_sort`、`kth_largest_heap`（`nums, k`） | 回傳第 k 大的數，重複的值各算一次（LeetCode 215） | `[3, 2, 1, 5, 6, 4]`，k = 2 → `5`；`[3, 2, 3, 1, 2, 4, 5, 5, 6]`，k = 4 → `4` |
| `top_k_largest(nums, k)` | 回傳最大的 k 個數，由大到小 | `[3, 2, 1, 5, 6, 4]`，k = 3 → `[6, 5, 4]` |

`1 <= k <= len(nums)`。

<details>
<summary>解法</summary>

**最直覺：排序**（O(n log n) 時間、O(n) 空間）

```python
def kth_largest_sort(nums, k):
    return sorted(nums, reverse=True)[k - 1]
```

**解法：大小為 k 的 min-heap**（面試的主解；O(n log k) 時間、O(k) 空間）

```python
def kth_largest_heap(nums, k):
    heap = []
    for x in nums:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]
```

**前 k 大：用內建的 `heapq.nlargest`**（O(n log k) 時間、O(k) 空間）

```python
def top_k_largest(nums, k):
    return heapq.nlargest(k, nums)
```

```python
nums = [3, 2, 1, 5, 6, 4]
print(kth_largest_sort(nums, 2), kth_largest_heap(nums, 2), top_k_largest(nums, 3))
dup = [3, 2, 3, 1, 2, 4, 5, 5, 6]
print(kth_largest_sort(dup, 4), kth_largest_heap(dup, 4), top_k_largest(dup, 4))
```

<!-- output -->
```text
5 5 [6, 5, 4]
4 4 [6, 5, 5, 4]
```
<!-- /output -->

</details>

---

## 11.6 LRU cache【加分】

<!-- solution: ch11_06_lru_cache -->

> 練習：[`practice/ch11_06_lru_cache.py`](practice/ch11_06_lru_cache.py) · 自我檢查：`python3 scripts/check.py ch11_06`

### 題目

實作一個容量固定的 cache（LeetCode 146）。LRU 是 Least Recently Used：滿了就丟掉**最久沒被用過**的那個。

| 方法 | 做什麼 |
|---|---|
| `LRUCache(capacity)` | 建立容量是 `capacity` 的 cache，`capacity >= 1` |
| `get(key)` | 有這個 key 就回傳它的值，沒有就回傳 `-1` |
| `put(key, value)` | 放入或更新 key；超過容量時，丟掉最久沒被用過的 key |

`get` 和 `put` 都算「用過」。例如容量 2：`put(1, 1)`、`put(2, 2)`、`get(1)` 回傳 1；接著 `put(3, 3)` 會丟掉 2，所以 `get(2)` 回傳 -1。

AI 應用裡常拿它來暫存模型或 API 的回應：同樣的問題不用再算一次，記憶體又不會無限長大。

<details>
<summary>解法</summary>

**最直覺：dict + list 記順序**（`get`、`put` 都是 O(capacity)）

```python
class LRUCacheList:
    def __init__(self, capacity):
        self.capacity = capacity
        self.values = {}
        self.order = []

    def get(self, key):
        if key not in self.values:
            return -1
        self.order.remove(key)
        self.order.append(key)
        return self.values[key]

    def put(self, key, value):
        if key in self.values:
            self.order.remove(key)
        elif len(self.values) == self.capacity:
            oldest = self.order.pop(0)
            del self.values[oldest]
        self.values[key] = value
        self.order.append(key)
```

**解法：`OrderedDict`**（面試的主解；`get`、`put` 都是 O(1)）

```python
from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)
```

```python
cache = LRUCache(2)
cache.put(1, 1)
cache.put(2, 2)
print(cache.get(1), list(cache.cache))
cache.put(3, 3)
print(cache.get(2), list(cache.cache))
cache.put(4, 4)
print(cache.get(1), cache.get(3), cache.get(4), list(cache.cache))
```

<!-- output -->
```text
1 [2, 1]
-1 [1, 3]
-1 3 4 [3, 4]
```
<!-- /output -->

```python
for cls in (LRUCacheList, LRUCache):
    cache = cls(2)
    cache.put(1, 1)
    cache.put(2, 2)
    first = cache.get(1)
    cache.put(3, 3)
    second = cache.get(2)
    cache.put(4, 4)
    print(cls.__name__, first, second, cache.get(1), cache.get(3), cache.get(4))
```

<!-- output -->
```text
LRUCacheList 1 -1 -1 3 4
LRUCache 1 -1 -1 3 4
```
<!-- /output -->

</details>

---

## 11.7 島嶼數量【加分】

<!-- solution: ch11_07_num_islands -->

> 練習：[`practice/ch11_07_num_islands.py`](practice/ch11_07_num_islands.py) · 自我檢查：`python3 scripts/check.py ch11_07`

### 題目

`grid` 是只有 `1`（陸地）和 `0`（水）的二維 list，**上下左右**相連的陸地算同一座島，回傳有幾座島。（LeetCode 200）

```text
1 1 0 0 0
1 1 0 0 0
0 0 1 0 0
0 0 0 1 1
```

這個 grid 有 3 座島：左上的 2 × 2 一座、中間一格一座、右下兩格一座。空的 grid 回傳 0。LeetCode 給的是字串 `"1"`、`"0"`，這裡用整數；換成字串只要把比較的 `1`、`0` 改成 `"1"`、`"0"`。

<details>
<summary>解法</summary>

**解法一：DFS（遞迴）**（面試的主解；O(rows × cols) 時間、O(rows × cols) 空間）

```python
def num_islands_dfs(grid):
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    seen = set()

    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return
        if grid[r][c] == 0 or (r, c) in seen:
            return
        seen.add((r, c))
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1 and (r, c) not in seen:
                count += 1
                dfs(r, c)
    return count
```

**解法二：BFS（queue）**（O(rows × cols) 時間、O(rows × cols) 空間）

```python
from collections import deque


def num_islands_bfs(grid):
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    seen = set()
    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 0 or (r, c) in seen:
                continue
            count += 1
            seen.add((r, c))
            queue = deque([(r, c)])
            while queue:
                cr, cc = queue.popleft()
                for nr, nc in ((cr + 1, cc), (cr - 1, cc), (cr, cc + 1), (cr, cc - 1)):
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1 and (nr, nc) not in seen:
                        seen.add((nr, nc))
                        queue.append((nr, nc))
    return count
```

```python
grid = [
    [1, 1, 0, 0, 0],
    [1, 1, 0, 0, 0],
    [0, 0, 1, 0, 0],
    [0, 0, 0, 1, 1],
]
print(num_islands_dfs(grid), num_islands_bfs(grid))
print(num_islands_dfs([[1, 0, 1], [1, 1, 1]]), num_islands_dfs([[1, 0], [0, 1]]), num_islands_dfs([]))
```

<!-- output -->
```text
3 3
1 2 0
```
<!-- /output -->

</details>

---

## 11.8 只出現一次的數字【加分】

<!-- solution: ch11_08_single_number -->

> 練習：[`practice/ch11_08_single_number.py`](practice/ch11_08_single_number.py) · 自我檢查：`python3 scripts/check.py ch11_08`

### 題目

`nums` 裡只有一個數字出現**一次**，其他每個數字都剛好出現**兩次**，回傳只出現一次的那個。`nums` 不會是空的。（LeetCode 136）

| 輸入 | 輸出 |
|---|---|
| `[2, 2, 1]` | `1` |
| `[4, 1, 2, 1, 2]` | `4` |
| `[1]` | `1` |

<details>
<summary>解法</summary>

**最直覺：dict 數次數**（O(n) 時間、O(n) 空間）

```python
def single_number_count(nums):
    counts = {}
    for x in nums:
        counts[x] = counts.get(x, 0) + 1
    for x, c in counts.items():
        if c == 1:
            return x
```

**解法一：set 進出**（O(n) 時間、O(n) 空間）

```python
def single_number_set(nums):
    seen = set()
    for x in nums:
        if x in seen:
            seen.remove(x)
        else:
            seen.add(x)
    return seen.pop()
```

**解法二：XOR**（面試的主解；O(n) 時間、O(1) 空間）

```python
def single_number_xor(nums):
    result = 0
    for x in nums:
        result ^= x
    return result
```

```python
for nums in ([2, 2, 1], [4, 1, 2, 1, 2], [1], [-3, 5, 5]):
    print(nums, single_number_count(nums), single_number_set(nums), single_number_xor(nums))
```

<!-- output -->
```text
[2, 2, 1] 1 1 1
[4, 1, 2, 1, 2] 4 4 4
[1] 1 1 1
[-3, 5, 5] -3 -3 -3
```
<!-- /output -->

</details>

---

## 11.9 課程安排（拓撲排序）【加分】

<!-- solution: ch11_09_course_schedule -->

> 練習：[`practice/ch11_09_course_schedule.py`](practice/ch11_09_course_schedule.py) · 自我檢查：`python3 scripts/check.py ch11_09`

### 題目

有 `num_courses` 門課，編號 0 到 `num_courses - 1`。`prerequisites` 裡的 `[a, b]` 代表「修 a 之前要先修完 b」。能不能把所有課都修完？（LeetCode 207）

| 輸入 | 輸出 |
|---|---|
| `2, [[1, 0]]` | `True`（先修 0，再修 1） |
| `2, [[1, 0], [0, 1]]` | `False`（0 和 1 互為先修） |
| `3, []` | `True` |

<details>
<summary>解法</summary>

**解法一：BFS（Kahn），入度 0 的先修**（面試的主解；O(V + E) 時間、O(V + E) 空間，V 是課數、E 是先修關係數）

```python
from collections import deque


def can_finish(num_courses, prerequisites):
    graph = [[] for _ in range(num_courses)]
    indegree = [0] * num_courses
    for course, pre in prerequisites:
        graph[pre].append(course)
        indegree[course] += 1
    queue = deque(c for c in range(num_courses) if indegree[c] == 0)
    taken = 0
    while queue:
        c = queue.popleft()
        taken += 1
        for nxt in graph[c]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)
    return taken == num_courses
```

**解法二：DFS，三種狀態抓環**（O(V + E) 時間、O(V + E) 空間）

```python
def can_finish_dfs(num_courses, prerequisites):
    graph = [[] for _ in range(num_courses)]
    for course, pre in prerequisites:
        graph[pre].append(course)
    state = [0] * num_courses  # 0 沒走過、1 正在走、2 走完了

    def has_cycle(c):
        if state[c] == 1:
            return True
        if state[c] == 2:
            return False
        state[c] = 1
        for nxt in graph[c]:
            if has_cycle(nxt):
                return True
        state[c] = 2
        return False

    for c in range(num_courses):
        if has_cycle(c):
            return False
    return True
```

```python
cases = [
    (2, [[1, 0]]),
    (2, [[1, 0], [0, 1]]),
    (4, [[1, 0], [2, 0], [3, 1], [3, 2]]),
    (4, [[1, 0], [2, 1], [3, 2], [1, 3]]),
    (3, []),
]
for n, pre in cases:
    print(n, pre, can_finish(n, pre), can_finish_dfs(n, pre))
```

<!-- output -->
```text
2 [[1, 0]] True True
2 [[1, 0], [0, 1]] False False
4 [[1, 0], [2, 0], [3, 1], [3, 2]] True True
4 [[1, 0], [2, 1], [3, 2], [1, 3]] False False
3 [] True True
```
<!-- /output -->

</details>

---

## 11.10 Trie（字首樹）【加分】

<!-- solution: ch11_10_trie -->

> 練習：[`practice/ch11_10_trie.py`](practice/ch11_10_trie.py) · 自我檢查：`python3 scripts/check.py ch11_10`

### 題目

實作一個 Trie（LeetCode 208）：

| 方法 | 做什麼 |
|---|---|
| `insert(word)` | 把 `word` 放進去 |
| `search(word)` | `word` 有沒有被**完整**放進去過 |
| `starts_with(prefix)` | 有沒有任何放進去的字是 `prefix` 開頭 |

例如放進 `"apple"` 之後，`search("apple")` 是 `True`、`search("app")` 是 `False`、`starts_with("app")` 是 `True`；再放進 `"app"`，`search("app")` 就變成 `True`。

AI 應用裡常用在自動完成（輸入字首，列出所有以它開頭的字）、指令或 prompt 範本的字首比對。

<details>
<summary>解法</summary>

**最直覺：list 存所有的字**（`insert` O(1)，`search`、`starts_with` O(N × L)，N 是字數、L 是字的長度）

```python
class TrieList:
    def __init__(self):
        self.words = []

    def insert(self, word):
        self.words.append(word)

    def search(self, word):
        return word in self.words

    def starts_with(self, prefix):
        return any(w.startswith(prefix) for w in self.words)
```

**解法：每個節點一個 dict**（面試的主解；每個操作 O(L)）

```python
class Trie:
    def __init__(self):
        self.children = {}
        self.is_end = False

    def insert(self, word):
        node = self
        for ch in word:
            if ch not in node.children:
                node.children[ch] = Trie()
            node = node.children[ch]
        node.is_end = True

    def search(self, word):
        node = self._find(word)
        return node is not None and node.is_end

    def starts_with(self, prefix):
        return self._find(prefix) is not None

    def _find(self, s):
        node = self
        for ch in s:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node
```

```python
trie = Trie()
trie.insert("apple")
print(trie.search("apple"), trie.search("app"), trie.starts_with("app"))
trie.insert("app")
print(trie.search("app"))
```

<!-- output -->
```text
True False True
True
```
<!-- /output -->

```python
for cls in (TrieList, Trie):
    t = cls()
    for w in ["apple", "app", "bat"]:
        t.insert(w)
    print(cls.__name__, t.search("app"), t.search("ap"), t.starts_with("ap"), t.starts_with("c"))
```

<!-- output -->
```text
TrieList True False True False
Trie True False True False
```
<!-- /output -->

</details>

---

## 11.11 數 1 的個數（位元運算）【加分】

<!-- solution: ch11_11_count_bits -->

> 練習：[`practice/ch11_11_count_bits.py`](practice/ch11_11_count_bits.py) · 自我檢查：`python3 scripts/check.py ch11_11`

### 題目

1. `hamming_weight(n)`：`n >= 0`，回傳 n 的**二進位**裡有幾個 1。（LeetCode 191）
2. `count_bits(n)`：回傳長度 `n + 1` 的 list，第 i 格是 i 的二進位裡有幾個 1。（LeetCode 338）

| 輸入 | 輸出 |
|---|---|
| `hamming_weight(11)` | `3`（11 的二進位是 `1011`） |
| `hamming_weight(0)` | `0` |
| `count_bits(5)` | `[0, 1, 1, 2, 1, 2]` |

<details>
<summary>解法</summary>

**用內建：`bin()`**（O(log n) 時間、O(log n) 空間）

```python
def hamming_weight_bin(n):
    return bin(n).count("1")
```

**解法：`n & (n - 1)` 消掉最低的 1**（面試的主解；O(1 的個數) 時間、O(1) 空間）

```python
def hamming_weight(n):
    count = 0
    while n:
        n &= n - 1
        count += 1
    return count
```

```python
for n in [11, 128, 255, 0]:
    print(n, bin(n), hamming_weight_bin(n), hamming_weight(n))
```

<!-- output -->
```text
11 0b1011 3 3
128 0b10000000 1 1
255 0b11111111 8 8
0 0b0 0 0
```
<!-- /output -->

**count_bits，最直覺：每個數各算一次**（O(n log n) 時間、O(n) 空間）

```python
def count_bits_each(n):
    return [hamming_weight(i) for i in range(n + 1)]
```

**count_bits，解法：用 `i >> 1` 已經算好的答案**（O(n) 時間、O(n) 空間）

```python
def count_bits(n):
    bits = [0] * (n + 1)
    for i in range(1, n + 1):
        bits[i] = bits[i >> 1] + (i & 1)
    return bits
```

```python
print(count_bits_each(5), count_bits(5))
print(count_bits(16))
```

<!-- output -->
```text
[0, 1, 1, 2, 1, 2] [0, 1, 1, 2, 1, 2]
[0, 1, 1, 2, 1, 2, 2, 3, 1, 2, 2, 3, 2, 3, 3, 4, 1]
```
<!-- /output -->

</details>
