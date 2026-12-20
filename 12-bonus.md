# 第 12 章 加分題【加分】

> **一句話重點**：二元樹的題目幾乎都是「根自己處理，左右子樹交給遞迴」，走訪、深度、翻轉、BST 都一樣；排列是「先選第一個，剩下的交給遞迴」；前 k 大用大小為 k 的 heap；LRU cache 是「dict 查得快，再記住使用順序」；島嶼數量是在網格上做 DFS 或 BFS；只出現一次的數字靠 XOR 互相抵銷。這章點到為止，講得出概念、寫得出短程式就夠了。

這章的題目在入門白板題比較少見。真的出現時，主管通常是想看你懂不懂**遞迴**，以及知不知道幾個現成的工具（`heapq`、`OrderedDict`、`deque`），不會要求最佳解。準備方式：

1. 每題讀過一次，能用自己的話講出第 3 部分「規律與做法」。
2. 每題的程式自己寫一次，跑過 `python3 scripts/check.py ch12`。
3. 追問看過就好，不用背。

| # | 題目 | 優先級 | 一句話 |
|---|---|---|---|
| 12.1 | [二元樹的走訪](#121-二元樹的走訪加分) | 【加分】 | 前序根左右、中序左根右、後序左右根，遞迴只差 `[root.val]` 放的位置；層序用 queue |
| 12.2 | [二元樹的最大深度和翻轉](#122-二元樹的最大深度和翻轉加分) | 【加分】 | 深度 = 1 + 左右比較深的那邊；翻轉 = 左右子樹各自翻好再對調；空樹是終止條件 |
| 12.3 | [二元搜尋樹的搜尋和插入](#123-二元搜尋樹的搜尋和插入加分) | 【加分】 | 比根小往左、比根大往右，只走一條路，O(h)；插入時遞迴的回傳值要接回 `root.left` / `root.right` |
| 12.4 | [排列組合的遞迴](#124-排列組合的遞迴加分) | 【加分】 | 每個位置輪流放還沒用過的數字，剩下的遞迴；共 n! 種，時間 O(n × n!) |
| 12.5 | [前 k 大的數](#125-前-k-大的數加分) | 【加分】 | 維持大小為 k 的 min-heap，多了就丟掉最小的，堆頂就是第 k 大；O(n log k) |
| 12.6 | [LRU cache](#126-lru-cache加分) | 【加分】 | `OrderedDict`：用到就 `move_to_end`，超過容量就 `popitem(last=False)` 丟掉最舊的 |
| 12.7 | [島嶼數量](#127-島嶼數量加分) | 【加分】 | 掃每一格，遇到沒走過的陸地就 +1，再用 DFS 或 BFS 把整座島標成走過 |
| 12.8 | [只出現一次的數字](#128-只出現一次的數字加分) | 【加分】 | `a ^ a = 0`、`a ^ 0 = a`，全部 XOR 起來，成對的互相抵銷，剩下的就是答案 |

---

## 12.1 二元樹的走訪【加分】

<!-- solution: ch12_01_tree_traversal -->

> 練習：[`practice/ch12_01_tree_traversal.py`](practice/ch12_01_tree_traversal.py) · 自我檢查：`python3 scripts/check.py ch12_01`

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

## 12.2 二元樹的最大深度和翻轉【加分】

<!-- solution: ch12_02_tree_depth_invert -->

> 練習：[`practice/ch12_02_tree_depth_invert.py`](practice/ch12_02_tree_depth_invert.py) · 自我檢查：`python3 scripts/check.py ch12_02`

### 1. 題目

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

左邊這棵的最大深度是 3（1 → 2 → 4）。空樹的深度是 0，翻轉後還是 `None`。`TreeNode` 的定義見 [12.1](#121-二元樹的走訪加分)。

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- 深度數的是**節點**個數，不是邊的個數：只有根的樹，深度是 1。
- 翻轉是**每一層**都左右對調，不是只換根的兩個小孩。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 深度算節點還是算邊？ | 兩種差 1 | 算節點（LeetCode 104） |
| 空樹的深度是多少？ | 遞迴的終止條件 | 0 |
| 翻轉可以直接改原本的樹，還是要建一棵新的？ | 決定要不要建新節點 | 直接改，回傳原本的根 |

</details>

### 3. 規律與做法

- 兩題都是「根自己處理，左右子樹交給遞迴」：
  - 深度：左右子樹的深度先算好，比較深的那邊再加上根自己的 1。空樹是 0。
  - 翻轉：左右子樹先各自翻好，再把它們對調。空樹直接回傳 `None`。
- 深度也可以用層序走訪（12.1 的 queue）來算：每處理完一層就 +1，總共幾層就是深度。

### 4. 程式

**最大深度，解法一：遞迴**（面試的主解）

```python
def max_depth(root):
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))
```

**最大深度，解法二：層序，數有幾層**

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

`for _ in range(len(queue))` 一次把這一層的節點處理完，跟 12.1 的追問 2 一樣。

**翻轉：遞迴**

```python
def invert_tree(root):
    if root is None:
        return None
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root
```

等號右邊的兩個遞迴都算完，才一起放回 `root.left` 和 `root.right`；分成兩行寫會出錯（見錯誤 2）。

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

翻轉後的層序 `[1, 3, 2, 5, 4]`，就是上面右邊那棵一層一層、由左到右讀出來的結果。

### 5. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 最大深度（遞迴） | O(n) | O(h)，h 是樹高，最差 O(n) |
| 最大深度（層序） | O(n) | O(w)，w 是最寬那層的節點數 |
| 翻轉（遞迴） | O(n) | O(h) |

**一句話怎麼講**：「每個節點只處理一次，時間 O(n)；遞迴的空間是樹的高度，平衡的樹是 O(log n)，一條直線時是 O(n)。」

### 6. 常見錯誤

**錯誤 1：只擋葉子，沒擋 `None`**

<details>
<summary>程式和執行結果</summary>

<!-- verify: error AttributeError -->

```python
def depth_leaf_only(root):
    if root.left is None and root.right is None:
        return 1
    return 1 + max(depth_leaf_only(root.left), depth_leaf_only(root.right))

print(depth_leaf_only(TreeNode(1, TreeNode(2), TreeNode(3))))
print(depth_leaf_only(TreeNode(1, TreeNode(2))))
```

<!-- output -->
```text
2
AttributeError: 'NoneType' object has no attribute 'left'
```
<!-- /output -->

兩個小孩都有時沒事；只有一個小孩時，另一邊是 `None`，遞迴下去對 `None` 拿 `.left` 就出錯。終止條件寫「`root is None` 回傳 0」，葉子自然會算出 1。

</details>

**錯誤 2：翻轉分成兩行寫**

<details>
<summary>程式和執行結果</summary>

```python
def invert_overwrite(root):
    if root is None:
        return None
    root.left = invert_overwrite(root.right)
    root.right = invert_overwrite(root.left)
    return root

root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
print(level_order(invert_overwrite(root)))
```

<!-- output -->
```text
[1, 3, 3]
```
<!-- /output -->

第一行就把 `root.left` 換成翻好的右子樹（節點 3），第二行再拿 `root.left` 去翻，拿到的已經是 3，不是原本的 2；2 那一整棵就不見了。要寫成同一行同時賦值，或先用變數存起來。

</details>

### 7. 追問與變化題

**追問 1：最小深度呢？**（LeetCode 111）

<details>
<summary>答案</summary>

最小深度是從根走到**最近的葉子**。直接把 `max` 換成 `min` 會錯：只有一邊有小孩時，空的那邊深度是 0，`min` 會選到它，但那邊根本沒有葉子。

```python
def min_depth_naive(root):
    if root is None:
        return 0
    return 1 + min(min_depth_naive(root.left), min_depth_naive(root.right))


def min_depth(root):
    if root is None:
        return 0
    if root.left is None:
        return 1 + min_depth(root.right)
    if root.right is None:
        return 1 + min_depth(root.left)
    return 1 + min(min_depth(root.left), min_depth(root.right))

full = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
one_side = TreeNode(1, TreeNode(2))
print(min_depth(full), min_depth_naive(full))
print(min_depth(one_side), min_depth_naive(one_side))
```

<!-- output -->
```text
2 2
2 1
```
<!-- /output -->

`one_side` 唯一的葉子是 2，最小深度是 2；直接換成 `min` 會得到 1。

</details>

**追問 2：怎麼判斷兩棵樹一不一樣？**（LeetCode 100）

<details>
<summary>答案</summary>

一樣是「根比完，左右子樹交給遞迴」：兩邊都空算一樣，只有一邊空或值不同就不一樣。

```python
def is_same_tree(p, q):
    if p is None and q is None:
        return True
    if p is None or q is None or p.val != q.val:
        return False
    return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)

a = TreeNode(1, TreeNode(2), TreeNode(3))
b = TreeNode(1, TreeNode(2), TreeNode(3))
print(is_same_tree(a, b))
invert_tree(b)
print(is_same_tree(a, b))
invert_tree(b)
print(is_same_tree(a, b))
```

<!-- output -->
```text
True
False
True
```
<!-- /output -->

翻轉一次就不一樣了，再翻一次又回到原樣。

</details>

---

## 12.3 二元搜尋樹的搜尋和插入【加分】

<!-- solution: ch12_03_bst_search_insert -->

> 練習：[`practice/ch12_03_bst_search_insert.py`](practice/ch12_03_bst_search_insert.py) · 自我檢查：`python3 scripts/check.py ch12_03`

### 1. 題目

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

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- 搜尋回傳的是**節點**，不是 `True` / `False`，也不是值。
- BST 的規則是**整個**左子樹都比較小，不只是左小孩（見追問 1）。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 值會重複嗎？一樣的值放哪邊？ | 決定比較用 `<` 還是 `<=` | 不會重複；真的一樣就放右邊 |
| 樹可能是空的嗎？ | 插入要回傳新節點當根 | 可能 |
| 插入後要維持平衡嗎？ | 平衡要旋轉，難很多 | 不用 |

</details>

### 3. 規律與做法

- **搜尋**：跟根比，一樣就找到了；比根小，答案只可能在左子樹，比根大只可能在右子樹。每一步都把另一邊整棵丟掉，跟[二分搜尋](07-search-sort.md#72-二分搜尋常考)是同一個想法。
- 只往下走一條路，所以遞迴和迴圈都好寫；迴圈版不用遞迴的堆疊空間。
- **插入**：照搜尋的路往下走，走到 `None` 的位置，就是新節點該放的地方。遞迴版回傳「放好之後的子樹」，父節點用 `root.left = ...` 或 `root.right = ...` 接回去。

### 4. 程式

**搜尋，解法一：遞迴**

```python
def search_bst(root, val):
    if root is None or root.val == val:
        return root
    if val < root.val:
        return search_bst(root.left, val)
    return search_bst(root.right, val)
```

**搜尋，解法二：迴圈**（面試的主解）

```python
def search_bst_iterative(root, val):
    node = root
    while node and node.val != val:
        node = node.left if val < node.val else node.right
    return node
```

**插入：遞迴**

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

照 4、2、7、1、3 的順序插入，就會得到題目那棵樹；它的中序是排好的（12.1 的追問 3）：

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

### 5. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 搜尋（遞迴） | O(h) | O(h)（遞迴深度） |
| 搜尋（迴圈） | O(h) | O(1) |
| 插入（遞迴） | O(h) | O(h) |

h 是樹高：平衡時大約 log n，最差（一條直線）是 n（見追問 2）。

**一句話怎麼講**：「每一步往下走一層，最多走樹高 h 步，所以是 O(h)；樹平衡時是 O(log n)，但照順序插入會退化成一條直線，變成 O(n)。」

### 6. 常見錯誤

**錯誤 1：插入時沒把回傳值接回去**

<details>
<summary>程式和執行結果</summary>

```python
def insert_no_link(root, val):
    if root is None:
        return TreeNode(val)
    if val < root.val:
        insert_no_link(root.left, val)
    else:
        insert_no_link(root.right, val)
    return root

root = None
for v in [4, 2, 7]:
    root = insert_no_link(root, v)
print(inorder(root))
```

<!-- output -->
```text
[4]
```
<!-- /output -->

新節點有建出來，但沒有人指到它，2 和 7 都不見了。遞迴回傳的子樹一定要接到 `root.left` 或 `root.right`。

</details>

**錯誤 2：遞迴搜尋忘了 `return`**

<details>
<summary>程式和執行結果</summary>

```python
def search_no_return(root, val):
    if root is None or root.val == val:
        return root
    if val < root.val:
        search_no_return(root.left, val)
    else:
        search_no_return(root.right, val)

root = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(7))
print(search_no_return(root, 4).val, search_no_return(root, 1))
```

<!-- output -->
```text
4 None
```
<!-- /output -->

要找的剛好是根時沒事；往下找時，下一層找到了也只是回傳給這一層，這一層沒有 `return`，就變成 `None`。

</details>

### 7. 追問與變化題

**追問 1：怎麼判斷一棵樹是不是 BST？**（LeetCode 98）

<details>
<summary>答案</summary>

只比較每個節點和它的左右小孩不夠：

```python
def is_bst_children_only(root):
    if root is None:
        return True
    if root.left and root.left.val >= root.val:
        return False
    if root.right and root.right.val <= root.val:
        return False
    return is_bst_children_only(root.left) and is_bst_children_only(root.right)


def is_bst(root, lo=float("-inf"), hi=float("inf")):
    if root is None:
        return True
    if not lo < root.val < hi:
        return False
    return is_bst(root.left, lo, root.val) and is_bst(root.right, root.val, hi)

bad = TreeNode(5, TreeNode(3, TreeNode(1), TreeNode(6)), TreeNode(8))
print(is_bst_children_only(bad), is_bst(bad), inorder(bad))
```

<!-- output -->
```text
True False [1, 3, 6, 5, 8]
```
<!-- /output -->

6 是 3 的右小孩（比 3 大沒錯），但它在 5 的左子樹裡，應該要比 5 小。正確的做法是往下傳一個範圍 `(lo, hi)`：往左走，上限變成目前的值；往右走，下限變成目前的值。也可以用 12.1 追問 3 的方法：中序要嚴格遞增，這棵的中序是 `[1, 3, 6, 5, 8]`。

</details>

**追問 2：BST 的搜尋一定是 O(log n) 嗎？**

<details>
<summary>答案</summary>

不一定，要看樹的形狀：

```python
def height(node):
    return 0 if node is None else 1 + max(height(node.left), height(node.right))

shuffled = None
for v in [4, 2, 6, 1, 3, 5, 7]:
    shuffled = insert_bst(shuffled, v)
in_order = None
for v in [1, 2, 3, 4, 5, 6, 7]:
    in_order = insert_bst(in_order, v)
print(height(shuffled), height(in_order))
```

<!-- output -->
```text
3 7
```
<!-- /output -->

一樣是 7 個數字，打散插入的樹高 3；照順序插入，每個新數字都比前面的大，一路往右接成一條直線，樹高 7，搜尋就退化成 O(n)。實務上會用會自動保持平衡的樹（紅黑樹、AVL 樹），面試講得出「要平衡才是 log n」就夠了。

</details>

---

## 12.4 排列組合的遞迴【加分】

<!-- solution: ch12_04_permutations -->

> 練習：[`practice/ch12_04_permutations.py`](practice/ch12_04_permutations.py) · 自我檢查：`python3 scripts/check.py ch12_04`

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

---

## 12.5 前 k 大的數【加分】

<!-- solution: ch12_05_top_k -->

> 練習：[`practice/ch12_05_top_k.py`](practice/ch12_05_top_k.py) · 自我檢查：`python3 scripts/check.py ch12_05`

### 1. 題目

寫兩種函式：

| 函式 | 做什麼 | 例子 |
|---|---|---|
| `kth_largest_sort`、`kth_largest_heap`（`nums, k`） | 回傳第 k 大的數，重複的值各算一次（LeetCode 215） | `[3, 2, 1, 5, 6, 4]`，k = 2 → `5`；`[3, 2, 3, 1, 2, 4, 5, 5, 6]`，k = 4 → `4` |
| `top_k_largest(nums, k)` | 回傳最大的 k 個數，由大到小 | `[3, 2, 1, 5, 6, 4]`，k = 3 → `[6, 5, 4]` |

`1 <= k <= len(nums)`。

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- 第 k 大是照**排好之後的位置**算，重複的值各算一次：`[6, 5, 5, 4]` 的第 3 大是 5，第 4 大才是 4（見錯誤 2）。
- k 從 1 開始：第 1 大就是最大的那個。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 重複的值算一次還是各算一次？ | 決定要不要去掉重複 | 各算一次（LeetCode 215） |
| k 會比 `nums` 的長度大嗎？ | heap 版不會報錯，會默默回傳錯的答案（見錯誤 3） | 不會 |
| 可以排序嗎？要多快？ | 排序 O(n log n)；heap 是 O(n log k) | 兩種都寫 |
| 可以改到輸入的 list 嗎？ | `nums.sort()` 會改到呼叫的人的資料 | 不改，用 `sorted` |

</details>

### 3. 規律與做法

- **最直覺**：由大到小排序，第 k 個（index `k - 1`）就是答案，O(n log n)。
- **heap**：其實只要記住「目前最大的 k 個」。用一個 min-heap，堆頂 `heap[0]` 是這 k 個裡最小的：
  - 每個數字先放進去；
  - 超過 k 個，就把最小的拿掉（`heappop`），它不可能是前 k 大了；
  - 全部走完，heap 裡剩下最大的 k 個，堆頂就是第 k 大。
- Python 的 `heapq` 只有 **min-heap**：`heappush` 放進去、`heappop` 拿出最小的，都是 O(log 大小)。
- 前 k 大可以直接用 `heapq.nlargest(k, nums)`，回傳由大到小的 k 個，做法相同。

heap 裡永遠只留目前最大的兩個（為了好讀，印的是排好的內容）：

```python
import heapq

heap = []
for x in [3, 2, 1, 5, 6, 4]:
    heapq.heappush(heap, x)
    if len(heap) > 2:
        heapq.heappop(heap)
    print(x, sorted(heap))
```

<!-- output -->
```text
3 [3]
2 [2, 3]
1 [2, 3]
5 [3, 5]
6 [5, 6]
4 [5, 6]
```
<!-- /output -->

### 4. 程式

**最直覺：排序**

```python
def kth_largest_sort(nums, k):
    return sorted(nums, reverse=True)[k - 1]
```

**解法：大小為 k 的 min-heap**（面試的主解）

```python
def kth_largest_heap(nums, k):
    heap = []
    for x in nums:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]
```

**前 k 大：用內建的 `heapq.nlargest`**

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

### 5. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 排序 | O(n log n) | O(n)（`sorted` 建一個新的 list） |
| 大小為 k 的 heap | O(n log k) | O(k) |
| `heapq.nlargest` | O(n log k) | O(k) |

**一句話怎麼講**：「每個數字進出 heap 一次，heap 最多 k 個，每次 O(log k)，總共 O(n log k)；k 比 n 小很多時比排序的 O(n log n) 快，空間也只要 O(k)。」

### 6. 常見錯誤

**錯誤 1：以為 `heapq` 是 max-heap**

<details>
<summary>程式和執行結果</summary>

```python
def kth_largest_wrong_heap(nums, k):
    heap = list(nums)
    heapq.heapify(heap)
    for _ in range(k - 1):
        heapq.heappop(heap)
    return heap[0]

print(kth_largest_wrong_heap([3, 2, 1, 5, 6, 4], 2), kth_largest_heap([3, 2, 1, 5, 6, 4], 2))
```

<!-- output -->
```text
2 5
```
<!-- /output -->

`heappop` 拿出來的是**最小**的，pop k − 1 次之後，堆頂是第 k **小**。Python 只有 min-heap；要 max-heap 就放負數（見追問 1）。

</details>

**錯誤 2：先去掉重複**

<details>
<summary>程式和執行結果</summary>

```python
def kth_largest_dedupe(nums, k):
    return sorted(set(nums), reverse=True)[k - 1]

dup = [3, 2, 3, 1, 2, 4, 5, 5, 6]
print(kth_largest_dedupe(dup, 4), kth_largest_sort(dup, 4))
```

<!-- output -->
```text
3 4
```
<!-- /output -->

兩個 5 被併成一個，排在第 4 的就變成 3。題目沒說要去重複就不要去；不確定就先問。

</details>

**錯誤 3：沒擋 k 比長度大**

<details>
<summary>程式和執行結果</summary>

<!-- verify: error IndexError -->

```python
print(kth_largest_heap([1, 2], 5))
print(kth_largest_sort([1, 2], 5))
```

<!-- output -->
```text
1
IndexError: list index out of range
```
<!-- /output -->

heap 版不會報錯：heap 裡只有兩個數字，直接回傳了 1，答案錯了卻看不出來；排序版至少會報錯。題目沒保證的話，開頭先檢查 `1 <= k <= len(nums)`。

</details>

### 7. 追問與變化題

**追問 1：需要 max-heap 怎麼辦？**

<details>
<summary>答案</summary>

放進去時取負號，拿出來再取一次負號；最小的負數就是最大的正數：

```python
import heapq

heap = [-x for x in [3, 2, 1, 5, 6, 4]]
heapq.heapify(heap)
print(-heapq.heappop(heap), -heapq.heappop(heap))
```

<!-- output -->
```text
6 5
```
<!-- /output -->

</details>

**追問 2：數字一直流進來，要隨時知道第 k 大？**（LeetCode 703）

<details>
<summary>答案</summary>

一直維持一個大小為 k 的 heap，每來一個數字 O(log k)，不用每次重新排序：

```python
class KthLargest:
    def __init__(self, k, nums):
        self.k = k
        self.heap = []
        for x in nums:
            self.add(x)

    def add(self, val):
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]

kth = KthLargest(3, [4, 5, 8, 2])
print([kth.add(v) for v in [3, 5, 10, 9, 4]])
```

<!-- output -->
```text
[4, 5, 5, 8, 8]
```
<!-- /output -->

要的是「出現次數」前 k 名的話，見 [6.8 的追問 1](06-arrays.md#68-找出現最多次的元素常考)。

</details>

---

## 12.6 LRU cache【加分】

<!-- solution: ch12_06_lru_cache -->

> 練習：[`practice/ch12_06_lru_cache.py`](practice/ch12_06_lru_cache.py) · 自我檢查：`python3 scripts/check.py ch12_06`

### 1. 題目

實作一個容量固定的 cache（LeetCode 146）。LRU 是 Least Recently Used：滿了就丟掉**最久沒被用過**的那個。

| 方法 | 做什麼 |
|---|---|
| `LRUCache(capacity)` | 建立容量是 `capacity` 的 cache，`capacity >= 1` |
| `get(key)` | 有這個 key 就回傳它的值，沒有就回傳 `-1` |
| `put(key, value)` | 放入或更新 key；超過容量時，丟掉最久沒被用過的 key |

`get` 和 `put` 都算「用過」。例如容量 2：`put(1, 1)`、`put(2, 2)`、`get(1)` 回傳 1；接著 `put(3, 3)` 會丟掉 2，所以 `get(2)` 回傳 -1。

AI 應用裡常拿它來暫存模型或 API 的回應：同樣的問題不用再算一次，記憶體又不會無限長大。

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- `get` 也算用過：被 `get` 過的 key 會變成最新的。
- `put` 一個已經存在的 key 是**更新**，不會多佔一個位置，但也算用過。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| `get`、`put` 要多快？ | LeetCode 要求 O(1)，用 list 記順序做不到 | 先寫直覺版，再改成 O(1) |
| 容量可能是 0 嗎？ | 0 的話什麼都存不了，要另外處理 | `capacity >= 1` |
| 可以用 `OrderedDict` 嗎？ | 不行的話要自己做 dict + 雙向 linked list（見追問 1） | 可以 |

</details>

### 3. 規律與做法

- 要同時做到兩件事：用 key 很快找到值（dict），以及知道誰最久沒用（要記順序）。
- **最直覺**：dict 存值，另外用一個 list 記使用順序，最久沒用的在最前面。用到一個 key，就把它從 list 裡拿掉、放到最後面；滿了就丟掉 list 最前面的。但 `list.remove` 和 `list.pop(0)` 都是 O(n)。
- **`OrderedDict`**：本身就記得 key 的順序，而且：
  - `move_to_end(key)`：把 key 移到最後面（變成最新的），O(1)；
  - `popitem(last=False)`：拿掉最前面（最舊的）那個，O(1)。
- 規則就是「用到就移到最後面，滿了就丟最前面」，`get`、`put` 都是 O(1)。

### 4. 程式

**最直覺：dict + list 記順序**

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

**解法：`OrderedDict`**（面試的主解）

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

`list(cache.cache)` 會由舊到新列出 key：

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

`get(1)` 之後 1 變成最新的，所以 `put(3, 3)` 丟掉的是 2；`put(4, 4)` 時最舊的是 1，丟掉 1。直覺版的結果一樣：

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

### 5. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| dict + list | `get`、`put` 都是 O(capacity)（`list.remove`、`pop(0)` 要搬動） | O(capacity) |
| `OrderedDict` | `get`、`put` 都是 O(1) | O(capacity) |

**一句話怎麼講**：「`OrderedDict` 底層是 dict 加一條雙向 linked list，查 key 是 O(1)，移到最後、拿掉最前面也是 O(1)，所以每次操作都是 O(1)；空間就是容量，O(capacity)。」

### 6. 常見錯誤

**錯誤 1：`get` 的時候沒有更新順序**

<details>
<summary>程式和執行結果</summary>

```python
from collections import OrderedDict


class LRUNoTouchOnGet:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        return self.cache.get(key, -1)

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)

for cls in (LRUNoTouchOnGet, LRUCache):
    cache = cls(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.get(1)
    cache.put(3, 3)
    print(cls.__name__, cache.get(1), cache.get(2))
```

<!-- output -->
```text
LRUNoTouchOnGet -1 2
LRUCache 1 -1
```
<!-- /output -->

1 剛被 `get` 過，應該是最新的；沒有移到最後面的話，它還排在最前面，`put(3, 3)` 就把它丟掉了。這變成「最早放進去的先丟」，不是「最久沒用的先丟」。

</details>

**錯誤 2：更新已經存在的 key 時沒有移到最後面**

<details>
<summary>程式和執行結果</summary>

```python
from collections import OrderedDict


class LRUNoTouchOnUpdate:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)

for cls in (LRUNoTouchOnUpdate, LRUCache):
    cache = cls(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.put(1, 10)
    cache.put(3, 3)
    print(cls.__name__, cache.get(1), cache.get(2))
```

<!-- output -->
```text
LRUNoTouchOnUpdate -1 2
LRUCache 10 -1
```
<!-- /output -->

對已經存在的 key 重新賦值，`OrderedDict` 裡的**位置不會變**。1 剛被更新過，卻還排在最前面，就被當成最舊的丟掉了。

</details>

### 7. 追問與變化題

**追問 1：不能用 `OrderedDict`，要自己做？**

<details>
<summary>答案</summary>

`OrderedDict` 裡面就是 dict 加一條雙向 linked list：dict 存「key → 節點」，linked list 記順序，最舊的在最前面。用一個假的頭 `head` 和假的尾 `tail`（跟第 9 章的 dummy 一樣），拿掉和接上節點都不用處理 `None`：

```python
class CacheNode:
    def __init__(self, key=0, value=0):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCacheLinked:
    def __init__(self, capacity):
        self.capacity = capacity
        self.nodes = {}
        self.head = CacheNode()
        self.tail = CacheNode()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _append(self, node):
        node.prev = self.tail.prev
        node.next = self.tail
        self.tail.prev.next = node
        self.tail.prev = node

    def get(self, key):
        if key not in self.nodes:
            return -1
        node = self.nodes[key]
        self._remove(node)
        self._append(node)
        return node.value

    def put(self, key, value):
        if key in self.nodes:
            self._remove(self.nodes[key])
        node = CacheNode(key, value)
        self.nodes[key] = node
        self._append(node)
        if len(self.nodes) > self.capacity:
            oldest = self.head.next
            self._remove(oldest)
            del self.nodes[oldest.key]

cache = LRUCacheLinked(2)
cache.put(1, 1)
cache.put(2, 2)
first = cache.get(1)
cache.put(3, 3)
second = cache.get(2)
cache.put(4, 4)
print(first, second, cache.get(1), cache.get(3), cache.get(4))
```

<!-- output -->
```text
1 -1 -1 3 4
```
<!-- /output -->

雙向的原因：要從中間拿掉一個節點，得同時改它前一個和後一個的箭頭；單向的話找不到前一個。節點裡也存 `key`，丟掉最舊的節點時，才知道要從 dict 刪掉哪個 key。

</details>

**追問 2：Python 內建的 `functools.lru_cache` 是什麼？**

<details>
<summary>答案</summary>

它是一個裝飾器，把函式的「參數 → 回傳值」存起來，用的就是 LRU 的規則（`maxsize` 是容量，`None` 是不限）：

```python
from functools import lru_cache


@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(80))
print(fib.cache_info())
```

<!-- output -->
```text
23416728348467685
CacheInfo(hits=78, misses=81, maxsize=None, currsize=81)
```
<!-- /output -->

[3.1 爬樓梯](03-recursion.md#31-爬樓梯必考)的記憶化也可以直接加這一行。

</details>

---

## 12.7 島嶼數量【加分】

<!-- solution: ch12_07_num_islands -->

> 練習：[`practice/ch12_07_num_islands.py`](practice/ch12_07_num_islands.py) · 自我檢查：`python3 scripts/check.py ch12_07`

### 1. 題目

`grid` 是只有 `1`（陸地）和 `0`（水）的二維 list，**上下左右**相連的陸地算同一座島，回傳有幾座島。（LeetCode 200）

```text
1 1 0 0 0
1 1 0 0 0
0 0 1 0 0
0 0 0 1 1
```

這個 grid 有 3 座島：左上的 2 × 2 一座、中間一格一座、右下兩格一座。空的 grid 回傳 0。LeetCode 給的是字串 `"1"`、`"0"`，這裡用整數；換成字串只要把比較的 `1`、`0` 改成 `"1"`、`"0"`。

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- 斜對角相鄰**不算**相連（見追問 1）。
- 數的是島的**個數**，不是陸地有幾格。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 格子是整數還是字串？ | `1 == "1"` 是 `False`，比較會全部失敗 | 整數 |
| 可以直接改 `grid` 嗎？ | 把走過的陸地改成 0 最省空間，但呼叫的人的資料就被改掉了（見錯誤 3） | 不改，用 set 記走過的 |
| 斜對角算相連嗎？ | 要看 4 個方向還是 8 個 | 不算，看 4 個方向 |
| `grid` 會很大嗎？ | 遞迴深度可能超過上限（見追問 2） | 不會 |

</details>

### 3. 規律與做法

- 一格一格掃。遇到一格**還沒走過的陸地**，就是發現了一座新的島：答案 +1，然後從這格出發，把跟它相連的陸地**全部標成走過**，之後掃到它們就不會再算一次。
- 「把相連的全部走過」有兩種寫法：
  - DFS（遞迴）：往上下左右四個方向遞迴，遇到出界、水、走過的就停。
  - BFS（queue）：起點放進 queue，每次拿一格出來，把它上下左右還沒走過的陸地放進去，跟 12.1 的層序一樣。
- 用 `seen` set 記走過的座標 `(r, c)`，不改到原本的 `grid`。

### 4. 程式

**解法一：DFS（遞迴）**（面試的主解）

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

`dfs` 先檢查有沒有出界，再看 `grid[r][c]`；順序反過來會出錯（見錯誤 2）。

**解法二：BFS（queue）**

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

放進 queue 的當下就標成走過，同一格才不會被放進去好幾次。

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

`[[1, 0, 1], [1, 1, 1]]` 是 U 形，靠下面那一列連成一座；`[[1, 0], [0, 1]]` 只有斜對角相鄰，是兩座。

### 5. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| DFS | O(rows × cols) | O(rows × cols)（`seen` 和最深的遞迴） |
| BFS | O(rows × cols) | O(rows × cols)（`seen` 和 queue） |

**一句話怎麼講**：「每一格只會被掃到一次、被四個鄰居各檢查一次，是常數次，所以時間 O(rows × cols)；`seen` 最多存全部的格子，空間也是 O(rows × cols)。」

### 6. 常見錯誤

**錯誤 1：只往右和往下走**

<details>
<summary>程式和執行結果</summary>

```python
def num_islands_two_dirs(grid):
    rows, cols = len(grid), len(grid[0])
    seen = set()

    def dfs(r, c):
        if r >= rows or c >= cols or grid[r][c] == 0 or (r, c) in seen:
            return
        seen.add((r, c))
        dfs(r + 1, c)
        dfs(r, c + 1)

    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1 and (r, c) not in seen:
                count += 1
                dfs(r, c)
    return count

u_shape = [[1, 0, 1], [1, 1, 1]]
print(num_islands_two_dirs(u_shape), num_islands_dfs(u_shape))
```

<!-- output -->
```text
2 1
```
<!-- /output -->

掃描是從左上往右下，看起來只要往右、往下就夠了；但 U 形右上角的 `(0, 2)` 要從 `(1, 2)` **往上**才走得到，就被當成另一座島。四個方向都要走。

</details>

**錯誤 2：先讀格子，才檢查出界**

<details>
<summary>程式和執行結果</summary>

<!-- verify: error IndexError -->

```python
def num_islands_check_cell_first(grid):
    rows, cols = len(grid), len(grid[0])
    seen = set()

    def dfs(r, c):
        if grid[r][c] == 0 or (r, c) in seen:
            return
        if r < 0 or r >= rows or c < 0 or c >= cols:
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

grid = [[1, 1], [0, 1]]
print(grid[-1])
print(num_islands_check_cell_first(grid))
```

<!-- output -->
```text
[0, 1]
IndexError: list index out of range
```
<!-- /output -->

`r` 走到 `rows` 時，`grid[r]` 直接 `IndexError`。`r` 是 -1 時更隱蔽：Python 不會報錯，而是讀到最後一列（第一行印出的 `[0, 1]`）。出界的檢查一定要放在最前面。

</details>

**錯誤 3：沒問就直接改 `grid`**

<details>
<summary>程式和執行結果</summary>

```python
def num_islands_sink(grid):
    rows, cols = len(grid), len(grid[0])

    def sink(r, c):
        if 0 <= r < rows and 0 <= c < cols and grid[r][c] == 1:
            grid[r][c] = 0
            sink(r + 1, c)
            sink(r - 1, c)
            sink(r, c + 1)
            sink(r, c - 1)

    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                count += 1
                sink(r, c)
    return count

grid = [[1, 1, 0], [0, 0, 1]]
print(num_islands_sink(grid), num_islands_sink(grid), grid)
```

<!-- output -->
```text
2 0 [[0, 0, 0], [0, 0, 0]]
```
<!-- /output -->

把走過的陸地改成 0（「把島淹掉」）很常見，不用 `seen`、比較省空間；但呼叫的人傳進來的 `grid` 被改光了，同一個 `grid` 再算一次就變成 0。所以要先問可不可以改；可以改的話，這是很好的優化。

</details>

### 7. 追問與變化題

**追問 1：斜對角也算相連？**

<details>
<summary>答案</summary>

方向從 4 個變成 8 個：`dr`、`dc` 各跑 -1、0、1（兩個都是 0 的那次是自己，已經在 `seen` 裡，會被跳過）。

```python
from collections import deque


def num_islands_8(grid):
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
                for dr in (-1, 0, 1):
                    for dc in (-1, 0, 1):
                        nr, nc = cr + dr, cc + dc
                        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1 and (nr, nc) not in seen:
                            seen.add((nr, nc))
                            queue.append((nr, nc))
    return count

diagonal = [[1, 0], [0, 1]]
print(num_islands_bfs(diagonal), num_islands_8(diagonal))
```

<!-- output -->
```text
2 1
```
<!-- /output -->

</details>

**追問 2：`grid` 很大時，遞迴版會怎樣？**

<details>
<summary>答案</summary>

<!-- verify: error RecursionError -->

```python
long_row = [[1] * 5000]
print(num_islands_bfs(long_row))
print(num_islands_dfs(long_row))
```

<!-- output -->
```text
1
RecursionError: maximum recursion depth exceeded
```
<!-- /output -->

一整列 5000 格的陸地，DFS 要一路遞迴 5000 層，超過 Python 預設的遞迴上限（1000）；BFS 用 queue，沒有這個問題。面試時說得出「grid 很大就改用 BFS，或自己用 stack」就夠了。

</details>

---

## 12.8 只出現一次的數字【加分】

<!-- solution: ch12_08_single_number -->

> 練習：[`practice/ch12_08_single_number.py`](practice/ch12_08_single_number.py) · 自我檢查：`python3 scripts/check.py ch12_08`

### 1. 題目

`nums` 裡只有一個數字出現**一次**，其他每個數字都剛好出現**兩次**，回傳只出現一次的那個。`nums` 不會是空的。（LeetCode 136）

| 輸入 | 輸出 |
|---|---|
| `[2, 2, 1]` | `1` |
| `[4, 1, 2, 1, 2]` | `4` |
| `[1]` | `1` |

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- 其他數字是**剛好兩次**；如果是三次，XOR 的做法就不能用（見追問 1）。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 其他數字一定剛好出現兩次嗎？ | XOR 靠的是「成對抵銷」 | 是 |
| 有負數嗎？ | Python 的整數 XOR 對負數也成立 | 可能有 |
| 要只用 O(1) 空間嗎？ | dict、set 都要 O(n) | 先寫 dict，再改成 XOR |

</details>

### 3. 規律與做法

- **最直覺**：用 dict 數每個數字出現幾次（[8.1](08-techniques.md#81-用字典計數常考) 的手法），再找次數是 1 的。
- **set**：第一次看到放進去，第二次看到拿出來；成對的都進出過一次，最後 set 裡只剩答案。
- **XOR（`^`）**：兩個位元一樣得 0、不一樣得 1。三個性質：
  - `a ^ a = 0`：自己跟自己抵銷；
  - `a ^ 0 = a`：跟 0 做 XOR 不變；
  - 順序不影響結果，可以任意交換、分組。
- 所以把全部數字 XOR 起來，成對的都變成 0，剩下的就是只出現一次的那個：

```python
print(5 ^ 5, 5 ^ 0, 3 ^ 5 ^ 3, 5 ^ 3 ^ 3)
print(bin(5), bin(3), bin(5 ^ 3))
print(4 ^ 1 ^ 2 ^ 1 ^ 2, 4 ^ (1 ^ 1) ^ (2 ^ 2))
```

<!-- output -->
```text
0 5 5 5
0b101 0b11 0b110
4 4
```
<!-- /output -->

5 是二進位 `101`、3 是 `011`，逐位比較，一樣的位得 0、不一樣的得 1，就是 `110`（6）。

### 4. 程式

**最直覺：dict 數次數**

```python
def single_number_count(nums):
    counts = {}
    for x in nums:
        counts[x] = counts.get(x, 0) + 1
    for x, c in counts.items():
        if c == 1:
            return x
```

**解法一：set 進出**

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

走完之後 set 裡只剩一個元素，`pop()` 拿出來就是答案。

**解法二：XOR**（面試的主解）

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

### 5. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| dict 數次數 | O(n) | O(n) |
| set 進出 | O(n) | O(n) |
| XOR | O(n) | O(1) |

**一句話怎麼講**：「走一次，時間 O(n)；XOR 只用一個變數，空間 O(1)；dict 和 set 要存看過的數字，空間 O(n)。」

### 6. 常見錯誤

**錯誤 1：把 `^` 當成次方**

<details>
<summary>程式和執行結果</summary>

```python
print(2 ^ 3, 2 ** 3)
print(10 ^ 2, 10 ** 2)
```

<!-- output -->
```text
1 8
8 100
```
<!-- /output -->

在 Python 裡 `^` 是 XOR，次方是 `**`。`2 ^ 3` 是二進位 `10` 和 `11` 逐位比較，得到 `01`，也就是 1。

</details>

**錯誤 2：結果的初始值設成 1**

<details>
<summary>程式和執行結果</summary>

```python
def single_number_start_one(nums):
    result = 1
    for x in nums:
        result ^= x
    return result

print(single_number_start_one([2, 2, 1]), single_number_xor([2, 2, 1]))
```

<!-- output -->
```text
0 1
```
<!-- /output -->

XOR 的「什麼都沒做」是 0（`a ^ 0 = a`），就像加法從 0 開始；從 1 開始，等於多 XOR 了一個 1，剛好把答案 1 抵銷掉。

</details>

### 7. 追問與變化題

**追問 1：其他數字都出現三次呢？**（LeetCode 137）

<details>
<summary>答案</summary>

XOR 不能用了：三個一樣的數字 XOR 起來不是 0。dict 數次數不靠成對，照樣是對的：

```python
print(2 ^ 2 ^ 2)
print(single_number_xor([2, 2, 3, 2]), single_number_count([2, 2, 3, 2]))
```

<!-- output -->
```text
2
1 3
```
<!-- /output -->

三個 2 XOR 起來還是 2，沒有抵銷，最後得到 2 ^ 3 = 1。只用 O(1) 空間的做法，是逐位數 1 出現幾次、再對 3 取餘數，屬於進階題，講得出方向就好。

</details>

**追問 2：有兩個數字只出現一次？**（LeetCode 260）

<details>
<summary>答案</summary>

全部 XOR 起來會得到 `a ^ b`（a ≠ b，所以不是 0）。`a ^ b` 裡是 1 的位，代表 a 和 b 在那一位不一樣；`x & -x` 可以取出 x 最低的那個 1。用這一位把所有數字分成兩組，a 和 b 會分在不同組，成對的數字一定在同一組，每組各自 XOR 就是答案：

```python
def two_single_numbers(nums):
    xor_all = 0
    for x in nums:
        xor_all ^= x
    low_bit = xor_all & -xor_all
    a = 0
    for x in nums:
        if x & low_bit:
            a ^= x
    return sorted([a, xor_all ^ a])

print(3 ^ 5, (3 ^ 5) & -(3 ^ 5))
print(two_single_numbers([1, 2, 1, 3, 2, 5]))
```

<!-- output -->
```text
6 2
[3, 5]
```
<!-- /output -->

</details>
