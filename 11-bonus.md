# 第 11 章 加分題【加分】

| # | 題目 | 優先級 |
|---|---|---|
| 11.1 | [二元樹的走訪](#111-二元樹的走訪加分) | 【加分】 |
| 11.2 | [二元樹的最大深度和翻轉](#112-二元樹的最大深度和翻轉加分) | 【加分】 |
| 11.3 | [前 k 大的數](#113-前-k-大的數加分) | 【加分】 |
| 11.4 | [LRU cache](#114-lru-cache加分) | 【加分】 |
| 11.5 | [島嶼數量](#115-島嶼數量加分) | 【加分】 |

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
<summary>思路</summary>

- **規律**：前序、中序、後序只差根什麼時候記下來：前序「根、左、右」，中序「左、根、右」，後序「左、右、根」。遞迴的終止條件都是空節點回傳 `[]`，再把左右子樹的結果接起來。
- **層序**：一層一層由左到右，先看到的先處理，用 queue：從前面 `popleft()` 拿一個節點，記下它的值，再把左右小孩放到後面，直到 queue 空了。
- **最常見的錯**：沒擋空節點，葉子的 `left` 是 `None`，再拿 `.val` 就出錯；層序用 stack（從後面拿），會先往深處鑽，不是一層一層。

</details>

<details>
<summary>解法</summary>

**前序、中序、後序：遞迴**（O(n) 時間、O(h) 空間，h 是樹高）

```python
def preorder(root):
    if root is None:
        return []
    return [root.val] + preorder(root.left) + preorder(root.right)

def inorder(root):
    if root is None:
        return []
    return inorder(root.left) + [root.val] + inorder(root.right)

def postorder(root):
    if root is None:
        return []
    return postorder(root.left) + postorder(root.right) + [root.val]

root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
print(preorder(root), inorder(root), postorder(root))
```

<!-- output -->
```text
[1, 2, 4, 5, 3] [4, 2, 5, 1, 3] [4, 5, 2, 3, 1]
```
<!-- /output -->

**層序：用 queue**（O(n) 時間、O(w) 空間，w 是最寬那層的節點數）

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

root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
print(level_order(root), level_order(None))
```

<!-- output -->
```text
[1, 2, 3, 4, 5] []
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
<summary>思路</summary>

- **規律**：根自己處理，左右子樹交給遞迴。深度 = 1 + 左右子樹比較深的那邊，空樹是 0；翻轉 = 左右子樹各自翻好再對調，空樹回傳 `None`。
- **也可以**：深度用層序走訪來算，每處理完一層就 +1。
- **最常見的錯**：終止條件只擋葉子、沒擋 `None`，只有一個小孩時會對 `None` 拿 `.left`；翻轉分成兩行寫，第一行就把 `root.left` 換掉了，要寫成同一行同時賦值。

</details>

<details>
<summary>解法</summary>

**最大深度：遞迴**（O(n) 時間、O(h) 空間，h 是樹高）

```python
def max_depth(root):
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))

root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
print(max_depth(root), max_depth(TreeNode(1)), max_depth(None))
```

<!-- output -->
```text
3 1 0
```
<!-- /output -->

**翻轉：遞迴**（O(n) 時間、O(h) 空間）

```python
def invert_tree(root):
    if root is None:
        return None
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root

root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
print(level_order(invert_tree(root)), invert_tree(None))
```

<!-- output -->
```text
[1, 3, 2, 5, 4] None
```
<!-- /output -->

</details>

---

## 11.3 前 k 大的數【加分】

<!-- solution: ch11_03_top_k -->

> 練習：[`practice/ch11_03_top_k.py`](practice/ch11_03_top_k.py) · 自我檢查：`python3 scripts/check.py ch11_03`

### 題目

寫兩種函式：

| 函式 | 做什麼 | 例子 |
|---|---|---|
| `kth_largest_sort`、`kth_largest_heap`（`nums, k`） | 回傳第 k 大的數，重複的值各算一次（LeetCode 215） | `[3, 2, 1, 5, 6, 4]`，k = 2 → `5`；`[3, 2, 3, 1, 2, 4, 5, 5, 6]`，k = 4 → `4` |
| `top_k_largest(nums, k)` | 回傳最大的 k 個數，由大到小 | `[3, 2, 1, 5, 6, 4]`，k = 3 → `[6, 5, 4]` |

`1 <= k <= len(nums)`。

<details>
<summary>思路</summary>

- **規律**：只要記住「目前最大的 k 個」。用大小為 k 的 min-heap：每個數字先放進去，超過 k 個就把最小的 `heappop` 掉；全部走完，堆頂 `heap[0]` 就是第 k 大，O(n log k)。
- **直覺解**：由大到小排序，拿第 k 個，O(n log n)。前 k 大直接用 `heapq.nlargest(k, nums)`。
- **最常見的錯**：以為 `heapq` 是 max-heap，Python 只有 min-heap，要 max-heap 就放負數；先去掉重複，`[6, 5, 5, 4]` 的第 3 大是 5，不是 4。

</details>

<details>
<summary>解法</summary>

**第 k 大：大小為 k 的 min-heap**（O(n log k) 時間、O(k) 空間）

```python
def kth_largest_heap(nums, k):
    heap = []
    for x in nums:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]

print(kth_largest_heap([3, 2, 1, 5, 6, 4], 2), kth_largest_heap([3, 2, 3, 1, 2, 4, 5, 5, 6], 4))
```

<!-- output -->
```text
5 4
```
<!-- /output -->

**前 k 大：用內建的 `heapq.nlargest`**（O(n log k) 時間、O(k) 空間）

```python
def top_k_largest(nums, k):
    return heapq.nlargest(k, nums)

print(top_k_largest([3, 2, 1, 5, 6, 4], 2), top_k_largest([1, 1, 1], 2))
```

<!-- output -->
```text
[6, 5] [1, 1]
```
<!-- /output -->

</details>

---

## 11.4 LRU cache【加分】

<!-- solution: ch11_04_lru_cache -->

> 練習：[`practice/ch11_04_lru_cache.py`](practice/ch11_04_lru_cache.py) · 自我檢查：`python3 scripts/check.py ch11_04`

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
<summary>思路</summary>

- **規律**：要同時做到兩件事：用 key 很快找到值（dict），以及知道誰最久沒用（記順序）。`OrderedDict` 兩個都有：用到就 `move_to_end(key)`，滿了就 `popitem(last=False)` 丟掉最前面的，`get`、`put` 都是 O(1)。
- **直覺解**：dict 存值，另外用 list 記使用順序，但 `list.remove`、`pop(0)` 都是 O(n)。
- **最常見的錯**：`get` 的時候沒有 `move_to_end`，被讀過的 key 還是最舊的；更新已經存在的 key 也要移到最後面，重新賦值不會改變它在 `OrderedDict` 裡的位置。

</details>

<details>
<summary>解法</summary>

**解法：`OrderedDict`**（`get`、`put` 都是 O(1)）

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

cache = LRUCache(2)
cache.put(1, 1)
cache.put(2, 2)
print(cache.get(1))
cache.put(3, 3)
print(cache.get(2), cache.get(3), list(cache.cache))
```

<!-- output -->
```text
1
-1 3 [1, 3]
```
<!-- /output -->

</details>

---

## 11.5 島嶼數量【加分】

<!-- solution: ch11_05_num_islands -->

> 練習：[`practice/ch11_05_num_islands.py`](practice/ch11_05_num_islands.py) · 自我檢查：`python3 scripts/check.py ch11_05`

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
<summary>思路</summary>

- **規律**：一格一格掃，遇到還沒走過的陸地就是一座新島，答案 +1，再從這格出發，把上下左右相連的陸地全部標成走過，之後掃到它們就不會再算一次。
- **DFS**：往上下左右遞迴，先檢查有沒有出界，再看是不是水或走過的；用 `seen` 記走過的座標，不改到原本的 `grid`。用 BFS（queue）走也可以，做法一樣。
- **最常見的錯**：只往右和往下走，U 形的島會被算成兩座；先讀 `grid[r][c]` 才檢查出界，`r` 是 -1 時不會報錯，而是讀到最後一列。

</details>

<details>
<summary>解法</summary>

**解法：DFS（遞迴）**（O(rows × cols) 時間、O(rows × cols) 空間）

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

grid = [[1, 1, 0, 0, 0], [1, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 1]]
print(num_islands_dfs(grid), num_islands_dfs([[1, 0, 1], [1, 1, 1]]), num_islands_dfs([]))
```

<!-- output -->
```text
3 1 0
```
<!-- /output -->

</details>

