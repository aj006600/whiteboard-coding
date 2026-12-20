# 第 10 章 加分題【加分】

> **一句話重點**：二元樹的前序、中序、後序只差在**根放在哪裡**；排列就是「先選第一個，剩下的交給遞迴」。這章點到為止，講得出概念、寫得出短程式就夠了。

這章的題目在入門白板題比較少見。真的出現時，主管通常是想看你懂不懂**遞迴**，不會要求最佳解。準備方式：

1. 每題讀過一次，能用自己的話講出第 3 部分「規律與做法」。
2. 每題的程式自己寫一次，跑過 `python3 scripts/check.py ch10`。
3. 追問看過就好，不用背。

| # | 題目 | 優先級 | 一句話 |
|---|---|---|---|
| 10.1 | [二元樹的走訪](#101-二元樹的走訪加分) | 【加分】 | 前序根左右、中序左根右、後序左右根，遞迴只差 `[root.val]` 放的位置；層序用 queue |
| 10.2 | [排列組合的遞迴](#102-排列組合的遞迴加分) | 【加分】 | 每個位置輪流放還沒用過的數字，剩下的遞迴；共 n! 種，時間 O(n × n!) |

---

## 10.1 二元樹的走訪【加分】

<!-- solution: ch10_01_tree_traversal -->

> 練習：[`practice/ch10_01_tree_traversal.py`](practice/ch10_01_tree_traversal.py) · 自我檢查：`python3 scripts/check.py ch10_01`

### 1. 題目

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

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- 「前、中、後」指的是**根**在什麼時候記下來，左子樹永遠在右子樹前面。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 要哪一種順序？ | 四種結果都不同 | 照題目說的；沒說就先問 |
| 回傳 list 還是印出來？ | 輸出格式不同 | 回傳 list |
| 空樹回傳什麼？ | 遞迴的終止條件 | `[]` |
| 樹會很深嗎？ | 遞迴深度等於樹的高度 | 不會超過遞迴上限 |

</details>

### 3. 規律與做法

三種深度優先的走訪，遞迴只差 `[root.val]` 放在哪裡，終止條件都是「空節點回傳 `[]`」：

| 走訪 | 回傳 |
|---|---|
| 前序 | `[root.val] + 左 + 右` |
| 中序 | `左 + [root.val] + 右` |
| 後序 | `左 + 右 + [root.val]` |

層序要「先看到的先處理」，用 queue（先進先出）：從前面拿出一個節點、記下它的值、把它的左右小孩放到 queue 後面，直到 queue 空了。

### 4. 程式

**前序、中序、後序：遞迴**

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

**對照：層序，用 queue**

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

`deque.popleft()` 是 O(1)；用 list 的 `pop(0)` 也會對，但每次要把後面的元素往前搬，是 O(n)。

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

### 5. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 前序、中序、後序（遞迴） | O(n)，每個節點走一次 | O(h)，h 是樹高；最差（一條直線）是 O(n) |
| 層序（queue） | O(n) | O(w)，w 是最寬那層的節點數，最差 O(n) |

**一句話怎麼講**：「每個節點只拜訪一次，時間 O(n)；遞迴的空間是樹的高度，層序的空間是最寬那一層。」

> 嚴格說，這裡用 `+` 串接 list 每層都會複製一次，最差會到 O(n × h)。要嚴格 O(n)，就傳同一個 list 進去 `append`（見追問 1 的寫法），面試時提一句就好。

### 6. 常見錯誤

**錯誤 1：沒處理空節點**

<details>
<summary>程式和執行結果</summary>

<!-- verify: error AttributeError -->

```python
def preorder_no_base(root):
    return [root.val] + preorder_no_base(root.left) + preorder_no_base(root.right)

print(preorder_no_base(TreeNode(1)))
```

<!-- output -->
```text
AttributeError: 'NoneType' object has no attribute 'val'
```
<!-- /output -->

葉子節點的 `left` 是 `None`，遞迴下去就會對 `None` 拿 `.val`。

</details>

**錯誤 2：遞迴的回傳值沒有接起來**

<details>
<summary>程式和執行結果</summary>

```python
def preorder_lost(root):
    if root is None:
        return []
    result = [root.val]
    preorder_lost(root.left)
    preorder_lost(root.right)
    return result

root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
print(preorder_lost(root), preorder(root))
```

<!-- output -->
```text
[1] [1, 2, 4, 5, 3]
```
<!-- /output -->

子樹算出來的 list 被丟掉了，只剩根。

</details>

**錯誤 3：層序用 stack（從後面拿）**

<details>
<summary>程式和執行結果</summary>

```python
def level_order_with_stack(root):
    result = []
    stack = [root]
    while stack:
        node = stack.pop()
        result.append(node.val)
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    return result

root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
print(level_order_with_stack(root), level_order(root))
```

<!-- output -->
```text
[1, 3, 2, 5, 4] [1, 2, 3, 4, 5]
```
<!-- /output -->

後進先出會先往深處鑽，不再是一層一層。層序一定要先進先出。

</details>

### 7. 追問與變化題

**追問 1：前序可以不用遞迴嗎？**

<details>
<summary>答案</summary>

用 stack 模擬遞迴。因為 stack 後進先出，要**先放右再放左**，左邊才會先被拿出來：

```python
def preorder_iterative(root):
    result = []
    stack = [root] if root else []
    while stack:
        node = stack.pop()
        result.append(node.val)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return result

root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
print(preorder_iterative(root), preorder(root))
```

<!-- output -->
```text
[1, 2, 4, 5, 3] [1, 2, 4, 5, 3]
```
<!-- /output -->

這也是一個 O(n) 的寫法：每個節點的值直接 `append` 到同一個 list，沒有串接。

</details>

**追問 2：層序要把每一層分開，回傳 `[[1], [2, 3], [4, 5]]`？**

<details>
<summary>答案</summary>

每一層開始時，queue 裡剛好是這一層的全部節點，先記下 `len(queue)`，只處理這麼多個：

```python
def level_order_by_level(root):
    if root is None:
        return []
    levels = []
    queue = deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        levels.append(level)
    return levels

root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
print(level_order_by_level(root))
```

<!-- output -->
```text
[[1], [2, 3], [4, 5]]
```
<!-- /output -->

</details>

**追問 3：中序有什麼特別的用途？**

<details>
<summary>答案</summary>

二元搜尋樹（BST，左邊都比根小、右邊都比根大）的中序走訪，剛好是**由小到大排好**的：

```python
bst = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(6))
print(inorder(bst))
```

<!-- output -->
```text
[1, 2, 3, 4, 6]
```
<!-- /output -->

所以「檢查一棵樹是不是 BST」可以看它的中序是不是遞增的。

</details>

---

## 10.2 排列組合的遞迴【加分】

<!-- solution: ch10_02_permutations -->

> 練習：[`practice/ch10_02_permutations.py`](practice/ch10_02_permutations.py) · 自我檢查：`python3 scripts/check.py ch10_02`

### 1. 題目

給一個沒有重複數字的 list，回傳所有排列（順序不同算不同）。

| 輸入 | 輸出 |
|---|---|
| `[1, 2, 3]` | `[[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]` |
| `[1]` | `[[1]]` |
| `[]` | `[[]]`（什麼都不放，也算一種排法） |

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- 排列是「順序不同算不同」（12 和 21 是兩種）；組合是「只看選了哪些」（12 和 21 是同一種）。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 數字會重複嗎？ | 有重複時要去掉一樣的排列（見追問 1） | 不會重複 |
| 回傳的順序有規定嗎？ | 決定要不要排序 | 沒有規定 |
| 可以用 `itertools` 嗎？ | 可以的話一行就好 | 兩種都寫 |
| 空的 list 回傳什麼？ | `[[]]` 和 `[]` 意思不同 | `[[]]` |

</details>

### 3. 規律與做法

- **遞迴的想法**：輪流讓每個數字當第一個，剩下的數字交給遞迴排好，再把第一個接在每個結果前面。終止條件：剩 0 或 1 個數字時，只有一種排法。
- **回溯（backtracking）的想法**：用一個 `path` 一格一格往下放，`used` 記哪些數字用過了。放滿 n 個就記下一個答案；**遞迴回來之後把剛剛放的拿掉**，換下一個數字試。

### 4. 程式

**用內建：`itertools.permutations`**

```python
from itertools import permutations


def permutations_builtin(nums):
    return [list(p) for p in permutations(nums)]
```

`permutations` 給的是 tuple，題目要 list 就轉一下。

**解法一：每次挑一個當第一個，剩下的遞迴**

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

`nums[:i] + nums[i + 1:]` 是「拿掉第 i 個之後剩下的」。終止條件回傳 `nums[:]` 的複本，避免回傳的 list 跟輸入是同一個物件。

**解法二：回溯**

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

### 5. 複雜度

共 n! 個排列，每個長度 n，所以時間 O(n × n!)；除了輸出之外，遞迴深度、`path`、`used` 都是 O(n)。

**一句話怎麼講**：「排列有 n 階乘種、每種長度 n，光輸出就要 O(n 乘 n 階乘)，所以沒辦法更快；額外空間是遞迴深度 O(n)。」

### 6. 常見錯誤

**錯誤 1：把 `path` 本身放進答案，沒有複製**

<details>
<summary>程式和執行結果</summary>

```python
def permutations_no_copy(nums):
    result = []
    path = []
    used = [False] * len(nums)

    def backtrack():
        if len(path) == len(nums):
            result.append(path)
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

print(permutations_no_copy([1, 2, 3]))
```

<!-- output -->
```text
[[], [], [], [], [], []]
```
<!-- /output -->

`result` 裡的 6 個元素都是**同一個** `path` 物件，最後 `path` 被 `pop` 到空，所以全部都是 `[]`。要放 `path[:]`。

</details>

**錯誤 2：回來之後忘了把 `used[i]` 改回 `False`**

<details>
<summary>程式和執行結果</summary>

```python
def permutations_forget_reset(nums):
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

    backtrack()
    return result

print(permutations_forget_reset([1, 2, 3]))
```

<!-- output -->
```text
[[1, 2, 3]]
```
<!-- /output -->

用過的數字一直被標成用過，第一個排列之後就沒有數字可以放了。回溯的規則是：**進去前做了什麼，回來後就要還原什麼**。

</details>

### 7. 追問與變化題

**追問 1：數字有重複怎麼辦，例如 `[1, 1, 2]`？**

<details>
<summary>答案</summary>

直接排會出現一樣的排列。最簡單是轉成 tuple 放進 set 去重，再排序：

```python
print(len(permutations_builtin([1, 1, 2])), permutations_builtin([1, 1, 2]))
unique = sorted(set(tuple(p) for p in permutations_builtin([1, 1, 2])))
print([list(p) for p in unique])
```

<!-- output -->
```text
6 [[1, 1, 2], [1, 2, 1], [1, 1, 2], [1, 2, 1], [2, 1, 1], [2, 1, 1]]
[[1, 1, 2], [1, 2, 1], [2, 1, 1]]
```
<!-- /output -->

更好的做法是先排序，回溯時同一層遇到「跟前一個一樣、而且前一個還沒用」就跳過，不會產生重複，面試講得出這個方向就夠了。

</details>

**追問 2：組合，從 n 個裡面挑 k 個（不看順序）？**

<details>
<summary>答案</summary>

和排列的差別是：挑過的位置之後**只往後面挑**（`start` 往後移），這樣 12 和 21 只會出現一次。

```python
def combinations_k(nums, k):
    result = []
    path = []

    def backtrack(start):
        if len(path) == k:
            result.append(path[:])
            return
        for i in range(start, len(nums)):
            path.append(nums[i])
            backtrack(i + 1)
            path.pop()

    backtrack(0)
    return result

print(combinations_k([1, 2, 3, 4], 2))
```

<!-- output -->
```text
[[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]
```
<!-- /output -->

內建的是 `itertools.combinations(nums, k)`。

</details>
