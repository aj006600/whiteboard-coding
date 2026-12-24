# 第 11 章 加分題【加分】

> **一句話重點**：這章點到為止，主管多半只是想看你懂不懂遞迴、知不知道 `heapq`、`OrderedDict`、`deque` 這些現成工具。二元樹「根自己處理，左右子樹交給遞迴」；排列「先選第一個，剩下的交給遞迴」；前 k 大用大小為 k 的 heap；LRU cache 是「dict 查得快，再記住使用順序」；島嶼數量是在網格上做 DFS 或 BFS；只出現一次的數字靠 XOR 互相抵銷；課程安排是拓撲排序，入度 0 的先修，修不完就是有環；Trie 用 dict 一層一層存字元，查字首只跟字的長度有關；數 1 的個數靠 `n & (n - 1)` 一次消掉一個 1。

| # | 題目 | 優先級 | 一句話 |
|---|---|---|---|
| 11.1 | [二元樹的走訪](#111-二元樹的走訪加分) | 【加分】 | 前序根左右、中序左根右、後序左右根，遞迴只差 `[root.val]` 放的位置；層序用 queue |
| 11.2 | [二元樹的最大深度和翻轉](#112-二元樹的最大深度和翻轉加分) | 【加分】 | 深度 = 1 + 左右比較深的那邊；翻轉 = 左右子樹各自翻好再對調；空樹是終止條件 |
| 11.3 | [二元搜尋樹的搜尋和插入](#113-二元搜尋樹的搜尋和插入加分) | 【加分】 | 比根小往左、比根大往右，只走一條路，O(h)；插入時遞迴的回傳值要接回 `root.left` / `root.right` |
| 11.4 | [排列組合的遞迴](#114-排列組合的遞迴加分) | 【加分】 | 每個位置輪流放還沒用過的數字，剩下的遞迴；共 n! 種，時間 O(n × n!) |
| 11.5 | [前 k 大的數](#115-前-k-大的數加分) | 【加分】 | 維持大小為 k 的 min-heap，多了就丟掉最小的，堆頂就是第 k 大；O(n log k) |
| 11.6 | [LRU cache](#116-lru-cache加分) | 【加分】 | `OrderedDict`：用到就 `move_to_end`，超過容量就 `popitem(last=False)` 丟掉最舊的 |
| 11.7 | [島嶼數量](#117-島嶼數量加分) | 【加分】 | 掃每一格，遇到沒走過的陸地就 +1，再用 DFS 或 BFS 把整座島標成走過 |
| 11.8 | [只出現一次的數字](#118-只出現一次的數字加分) | 【加分】 | `a ^ a = 0`、`a ^ 0 = a`，全部 XOR 起來，成對的互相抵銷，剩下的就是答案 |
| 11.9 | [課程安排（拓撲排序）](#119-課程安排拓撲排序加分) | 【加分】 | 入度 0 的課先修，修完就把它指向的課入度 -1；全部修得完就沒有環；DFS 用三種狀態抓環 |
| 11.10 | [Trie（字首樹）](#1110-trie字首樹加分) | 【加分】 | 每個節點用 dict 存「字元 → 子節點」再記是不是結尾；`search` 要看結尾，`starts_with` 只要走得通 |
| 11.11 | [數 1 的個數（位元運算）](#1111-數-1-的個數位元運算加分) | 【加分】 | `n & (n - 1)` 消掉最低的 1，消幾次就有幾個；`count_bits` 用 `bits[i >> 1] + (i & 1)` |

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

### 解法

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

<details>
<summary>規律與做法</summary>

三種深度優先的走訪，遞迴只差 `[root.val]` 放在哪裡，終止條件都是「空節點回傳 `[]`」：

| 走訪 | 回傳 |
|---|---|
| 前序 | `[root.val] + 左 + 右` |
| 中序 | `左 + [root.val] + 右` |
| 後序 | `左 + 右 + [root.val]` |

層序要「先看到的先處理」，用 queue（先進先出）：從前面拿出一個節點、記下它的值、把它的左右小孩放到 queue 後面，直到 queue 空了。

**對照：層序，用 queue**

`deque.popleft()` 是 O(1)；用 list 的 `pop(0)` 也會對，但每次要把後面的元素往前搬，是 O(n)。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| 前序、中序、後序（遞迴） | O(n)，每個節點走一次 | O(h)，h 是樹高；最差（一條直線）是 O(n) |
| 層序（queue） | O(n) | O(w)，w 是最寬那層的節點數，最差 O(n) |

**一句話怎麼講**：「每個節點只拜訪一次，時間 O(n)；遞迴的空間是樹的高度，層序的空間是最寬那一層。」

> 嚴格說，這裡用 `+` 串接 list 每層都會複製一次，最差會到 O(n × h)。要嚴格 O(n)，就傳同一個 list 進去 `append`（見追問 1 的寫法），面試時提一句就好。

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：沒處理空節點**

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

**錯誤 2：遞迴的回傳值沒有接起來**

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

**錯誤 3：層序用 stack（從後面拿）**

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

<details>
<summary>追問與變化題</summary>

**追問 1：前序可以不用遞迴嗎？**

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

**追問 2：層序要把每一層分開，回傳 `[[1], [2, 3], [4, 5]]`？**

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

**追問 3：中序有什麼特別的用途？**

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

### 解法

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

**翻轉：遞迴**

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

<details>
<summary>規律與做法</summary>

- 兩題都是「根自己處理，左右子樹交給遞迴」：
  - 深度：左右子樹的深度先算好，比較深的那邊再加上根自己的 1。空樹是 0。
  - 翻轉：左右子樹先各自翻好，再把它們對調。空樹直接回傳 `None`。
- 深度也可以用層序走訪（11.1 的 queue）來算：每處理完一層就 +1，總共幾層就是深度。

**最大深度，解法二：層序，數有幾層**

`for _ in range(len(queue))` 一次把這一層的節點處理完，跟 11.1 的追問 2 一樣。

**翻轉：遞迴**

等號右邊的兩個遞迴都算完，才一起放回 `root.left` 和 `root.right`；分成兩行寫會出錯（見錯誤 2）。

翻轉後的層序 `[1, 3, 2, 5, 4]`，就是上面右邊那棵一層一層、由左到右讀出來的結果。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| 最大深度（遞迴） | O(n) | O(h)，h 是樹高，最差 O(n) |
| 最大深度（層序） | O(n) | O(w)，w 是最寬那層的節點數 |
| 翻轉（遞迴） | O(n) | O(h) |

**一句話怎麼講**：「每個節點只處理一次，時間 O(n)；遞迴的空間是樹的高度，平衡的樹是 O(log n)，一條直線時是 O(n)。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：只擋葉子，沒擋 `None`**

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

**錯誤 2：翻轉分成兩行寫**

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

<details>
<summary>追問與變化題</summary>

**追問 1：最小深度呢？**（LeetCode 111）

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

**追問 2：怎麼判斷兩棵樹一不一樣？**（LeetCode 100）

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

### 解法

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

<details>
<summary>規律與做法</summary>

- **搜尋**：跟根比，一樣就找到了；比根小，答案只可能在左子樹，比根大只可能在右子樹。每一步都把另一邊整棵丟掉，跟[二分搜尋](07-search-sort.md#72-二分搜尋常考)是同一個想法。
- 只往下走一條路，所以遞迴和迴圈都好寫；迴圈版不用遞迴的堆疊空間。
- **插入**：照搜尋的路往下走，走到 `None` 的位置，就是新節點該放的地方。遞迴版回傳「放好之後的子樹」，父節點用 `root.left = ...` 或 `root.right = ...` 接回去。

**插入：遞迴**

照 4、2、7、1、3 的順序插入，就會得到題目那棵樹；它的中序是排好的（11.1 的追問 3）：

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| 搜尋（遞迴） | O(h) | O(h)（遞迴深度） |
| 搜尋（迴圈） | O(h) | O(1) |
| 插入（遞迴） | O(h) | O(h) |

h 是樹高：平衡時大約 log n，最差（一條直線）是 n（見追問 2）。

**一句話怎麼講**：「每一步往下走一層，最多走樹高 h 步，所以是 O(h)；樹平衡時是 O(log n)，但照順序插入會退化成一條直線，變成 O(n)。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：插入時沒把回傳值接回去**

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

**錯誤 2：遞迴搜尋忘了 `return`**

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

<details>
<summary>追問與變化題</summary>

**追問 1：怎麼判斷一棵樹是不是 BST？**（LeetCode 98）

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

6 是 3 的右小孩（比 3 大沒錯），但它在 5 的左子樹裡，應該要比 5 小。正確的做法是往下傳一個範圍 `(lo, hi)`：往左走，上限變成目前的值；往右走，下限變成目前的值。也可以用 11.1 追問 3 的方法：中序要嚴格遞增，這棵的中序是 `[1, 3, 6, 5, 8]`。

**追問 2：BST 的搜尋一定是 O(log n) 嗎？**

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

### 解法

**用內建：`itertools.permutations`**

```python
from itertools import permutations


def permutations_builtin(nums):
    return [list(p) for p in permutations(nums)]
```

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

<details>
<summary>規律與做法</summary>

- **遞迴的想法**：輪流讓每個數字當第一個，剩下的數字交給遞迴排好，再把第一個接在每個結果前面。終止條件：剩 0 或 1 個數字時，只有一種排法。
- **回溯（backtracking）的想法**：用一個 `path` 一格一格往下放，`used` 記哪些數字用過了。放滿 n 個就記下一個答案；**遞迴回來之後把剛剛放的拿掉**，換下一個數字試。

**用內建：`itertools.permutations`**

`permutations` 給的是 tuple，題目要 list 就轉一下。

**解法一：每次挑一個當第一個，剩下的遞迴**

`nums[:i] + nums[i + 1:]` 是「拿掉第 i 個之後剩下的」。終止條件回傳 `nums[:]` 的複本，避免回傳的 list 跟輸入是同一個物件。

</details>

<details>
<summary>複雜度</summary>

共 n! 個排列，每個長度 n，所以時間 O(n × n!)；除了輸出之外，遞迴深度、`path`、`used` 都是 O(n)。

**一句話怎麼講**：「排列有 n 階乘種、每種長度 n，光輸出就要 O(n 乘 n 階乘)，所以沒辦法更快；額外空間是遞迴深度 O(n)。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：把 `path` 本身放進答案，沒有複製**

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

**錯誤 2：回來之後忘了把 `used[i]` 改回 `False`**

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

<details>
<summary>追問與變化題</summary>

**追問 1：數字有重複怎麼辦，例如 `[1, 1, 2]`？**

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

**追問 2：組合，從 n 個裡面挑 k 個（不看順序）？**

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

### 解法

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

<details>
<summary>規律與做法</summary>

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

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| 排序 | O(n log n) | O(n)（`sorted` 建一個新的 list） |
| 大小為 k 的 heap | O(n log k) | O(k) |
| `heapq.nlargest` | O(n log k) | O(k) |

**一句話怎麼講**：「每個數字進出 heap 一次，heap 最多 k 個，每次 O(log k)，總共 O(n log k)；k 比 n 小很多時比排序的 O(n log n) 快，空間也只要 O(k)。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：以為 `heapq` 是 max-heap**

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

**錯誤 2：先去掉重複**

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

**錯誤 3：沒擋 k 比長度大**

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

<details>
<summary>追問與變化題</summary>

**追問 1：需要 max-heap 怎麼辦？**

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

**追問 2：數字一直流進來，要隨時知道第 k 大？**（LeetCode 703）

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

要的是「出現次數」前 k 名的話，見 [5.8 的追問 1](05-arrays.md#58-找出現最多次的元素常考)。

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

### 解法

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

<details>
<summary>規律與做法</summary>

- 要同時做到兩件事：用 key 很快找到值（dict），以及知道誰最久沒用（要記順序）。
- **最直覺**：dict 存值，另外用一個 list 記使用順序，最久沒用的在最前面。用到一個 key，就把它從 list 裡拿掉、放到最後面；滿了就丟掉 list 最前面的。但 `list.remove` 和 `list.pop(0)` 都是 O(n)。
- **`OrderedDict`**：本身就記得 key 的順序，而且：
  - `move_to_end(key)`：把 key 移到最後面（變成最新的），O(1)；
  - `popitem(last=False)`：拿掉最前面（最舊的）那個，O(1)。
- 規則就是「用到就移到最後面，滿了就丟最前面」，`get`、`put` 都是 O(1)。

**解法：`OrderedDict`**（面試的主解）

`list(cache.cache)` 會由舊到新列出 key：

`get(1)` 之後 1 變成最新的，所以 `put(3, 3)` 丟掉的是 2；`put(4, 4)` 時最舊的是 1，丟掉 1。直覺版的結果一樣：

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| dict + list | `get`、`put` 都是 O(capacity)（`list.remove`、`pop(0)` 要搬動） | O(capacity) |
| `OrderedDict` | `get`、`put` 都是 O(1) | O(capacity) |

**一句話怎麼講**：「`OrderedDict` 底層是 dict 加一條雙向 linked list，查 key 是 O(1)，移到最後、拿掉最前面也是 O(1)，所以每次操作都是 O(1)；空間就是容量，O(capacity)。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：`get` 的時候沒有更新順序**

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

**錯誤 2：更新已經存在的 key 時沒有移到最後面**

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

<details>
<summary>追問與變化題</summary>

**追問 1：不能用 `OrderedDict`，要自己做？**

`OrderedDict` 裡面就是 dict 加一條雙向 linked list：dict 存「key → 節點」，linked list 記順序，最舊的在最前面。用一個假的頭 `head` 和假的尾 `tail`（跟第 8 章的 dummy 一樣），拿掉和接上節點都不用處理 `None`：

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

**追問 2：Python 內建的 `functools.lru_cache` 是什麼？**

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

[2.1 爬樓梯](02-recursion.md#21-爬樓梯與費氏數列必考)的記憶化也可以直接加這一行。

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

### 解法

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

<details>
<summary>規律與做法</summary>

- 一格一格掃。遇到一格**還沒走過的陸地**，就是發現了一座新的島：答案 +1，然後從這格出發，把跟它相連的陸地**全部標成走過**，之後掃到它們就不會再算一次。
- 「把相連的全部走過」有兩種寫法：
  - DFS（遞迴）：往上下左右四個方向遞迴，遇到出界、水、走過的就停。
  - BFS（queue）：起點放進 queue，每次拿一格出來，把它上下左右還沒走過的陸地放進去，跟 11.1 的層序一樣。
- 用 `seen` set 記走過的座標 `(r, c)`，不改到原本的 `grid`。

**解法一：DFS（遞迴）**（面試的主解）

`dfs` 先檢查有沒有出界，再看 `grid[r][c]`；順序反過來會出錯（見錯誤 2）。

**解法二：BFS（queue）**

放進 queue 的當下就標成走過，同一格才不會被放進去好幾次。

`[[1, 0, 1], [1, 1, 1]]` 是 U 形，靠下面那一列連成一座；`[[1, 0], [0, 1]]` 只有斜對角相鄰，是兩座。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| DFS | O(rows × cols) | O(rows × cols)（`seen` 和最深的遞迴） |
| BFS | O(rows × cols) | O(rows × cols)（`seen` 和 queue） |

**一句話怎麼講**：「每一格只會被掃到一次、被四個鄰居各檢查一次，是常數次，所以時間 O(rows × cols)；`seen` 最多存全部的格子，空間也是 O(rows × cols)。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：只往右和往下走**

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

**錯誤 2：先讀格子，才檢查出界**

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

**錯誤 3：沒問就直接改 `grid`**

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

<details>
<summary>追問與變化題</summary>

**追問 1：斜對角也算相連？**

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

**追問 2：`grid` 很大時，遞迴版會怎樣？**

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

### 解法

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

<details>
<summary>規律與做法</summary>

- **最直覺**：用 dict 數每個數字出現幾次（[10.1](10-techniques.md#101-用字典計數常考) 的手法），再找次數是 1 的。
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

**解法一：set 進出**

走完之後 set 裡只剩一個元素，`pop()` 拿出來就是答案。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| dict 數次數 | O(n) | O(n) |
| set 進出 | O(n) | O(n) |
| XOR | O(n) | O(1) |

**一句話怎麼講**：「走一次，時間 O(n)；XOR 只用一個變數，空間 O(1)；dict 和 set 要存看過的數字，空間 O(n)。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：把 `^` 當成次方**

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

**錯誤 2：結果的初始值設成 1**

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

<details>
<summary>追問與變化題</summary>

**追問 1：其他數字都出現三次呢？**（LeetCode 137）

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

**追問 2：有兩個數字只出現一次？**（LeetCode 260）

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

### 解法

**解法一：BFS（Kahn），入度 0 的先修**（面試的主解）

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

**解法二：DFS，三種狀態抓環**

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

<details>
<summary>容易看錯的地方</summary>

- `[a, b]` 是「修 a 之前要先修 b」，箭頭是 **b → a**，不是 a → b。只回答能不能修完時，箭頭畫反答案剛好一樣（環反過來還是環），但要排出修課順序時，畫反會整個顛倒（見追問 1）。
- 能不能修完，等於「圖裡有沒有環」，跟課的總數多少無關。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| `[a, b]` 的方向是哪一邊先修？ | 決定箭頭方向；要排順序時畫反會整個顛倒 | 修 a 之前要先修 b |
| 會有重複的先修、或自己是自己的先修嗎？ | `[0, 0]` 是自己指向自己，也是環 | 可能有，照樣算 |
| 只要回答能不能，還是要排出順序？ | 要順序就是追問 1 | 只回答能不能 |

</details>

<details>
<summary>規律與做法</summary>

- 把每門課當成一個點，「修 a 之前要先修 b」當成 b → a 的箭頭。所有課都修得完，等於這張圖**沒有環**；有環的話，環上每門課都在等另一門，永遠修不了。
- **BFS（Kahn）**：入度 = 還有幾門先修課沒修。
  - 入度 0 的課現在就能修，全部放進 queue。
  - 每修完一門（從 queue 拿出來），就把它指向的課入度 -1；變成 0 的再放進 queue。
  - 最後修過的課數等於總數，就沒有環。環上的課入度永遠不會變成 0，不會被修到。
- **DFS 三種狀態**：0 沒走過、1 正在走（在目前這條路上）、2 走完了（確定從它出發沒有環）。
  - 走到「正在走」的課，代表繞回目前這條路上，就是環。
  - 走到「走完了」的課直接跳過：那是從別條路已經檢查過的，**不是環**。只用「走過 / 沒走過」兩種狀態，會把它誤判成環（見錯誤 1）。

上面的例子：第 3 組是菱形（0 → 1、0 → 2、1 → 3、2 → 3），課 3 有兩條路走到，但沒有環；第 4 組的 1 → 2 → 3 → 1 是環。

</details>

<details>
<summary>複雜度</summary>

V 是課數、E 是先修關係的個數。

| 寫法 | 時間 | 空間 |
|---|---|---|
| BFS（Kahn） | O(V + E) | O(V + E)（圖和入度） |
| DFS 三種狀態 | O(V + E) | O(V + E)（圖，加上最深 O(V) 的遞迴） |

**一句話怎麼講**：「每門課進出 queue 一次、每條先修關係只減一次入度，時間 O(V + E)；圖本身要 O(V + E) 的空間。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：DFS 只用「走過 / 沒走過」兩種狀態**

```python
def can_finish_visited_only(num_courses, prerequisites):
    graph = [[] for _ in range(num_courses)]
    for course, pre in prerequisites:
        graph[pre].append(course)
    visited = set()

    def has_cycle(c):
        if c in visited:
            return True
        visited.add(c)
        for nxt in graph[c]:
            if has_cycle(nxt):
                return True
        return False

    for c in range(num_courses):
        if c not in visited and has_cycle(c):
            return False
    return True

diamond = [[1, 0], [2, 0], [3, 1], [3, 2]]
print(can_finish_visited_only(4, diamond), can_finish(4, diamond))
```

<!-- output -->
```text
False True
```
<!-- /output -->

菱形沒有環，但從 0 → 1 → 3 走過 3 之後，再從 0 → 2 → 3 走到 3，就被當成「繞回來了」。要分清楚「正在走」（同一條路上，是環）和「走完了」（別條路走過，不是環）。

**錯誤 2：入度加在先修課上**

```python
def can_finish_wrong_indegree(num_courses, prerequisites):
    graph = [[] for _ in range(num_courses)]
    indegree = [0] * num_courses
    for course, pre in prerequisites:
        graph[pre].append(course)
        indegree[pre] += 1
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

print(can_finish_wrong_indegree(2, [[1, 0]]), can_finish(2, [[1, 0]]))
```

<!-- output -->
```text
False True
```
<!-- /output -->

入度要算在「被指到」的那門課（`course`）上。加到 `pre` 上，一開始能修的變成課 1，修完課 1 卻沒有東西可以減，課 0 永遠修不到，明明修得完卻回傳 `False`。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：排出一個可以的修課順序？**（LeetCode 210）

BFS 從 queue 拿出來的順序就是答案；有環時修不完，回傳空的 list：

```python
def find_order(num_courses, prerequisites):
    graph = [[] for _ in range(num_courses)]
    indegree = [0] * num_courses
    for course, pre in prerequisites:
        graph[pre].append(course)
        indegree[course] += 1
    queue = deque(c for c in range(num_courses) if indegree[c] == 0)
    order = []
    while queue:
        c = queue.popleft()
        order.append(c)
        for nxt in graph[c]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)
    return order if len(order) == num_courses else []

print(find_order(4, [[1, 0], [2, 0], [3, 1], [3, 2]]))
print(find_order(2, [[1, 0], [0, 1]]))
```

<!-- output -->
```text
[0, 1, 2, 3]
[]
```
<!-- /output -->

順序可能不只一種（1 和 2 誰先都可以），面試時說「回傳其中一種」就好。

**追問 2：AI 應用會用到拓撲排序嗎？**

會。工作流程或 agent 的步驟彼此有依賴時（例如先 embed、再 retrieve、再 rerank、最後產生回答），就要排出執行順序，並在有循環依賴時報錯。Python 標準函式庫的 `graphlib` 就有現成的：

```python
from graphlib import TopologicalSorter

steps = {"answer": {"retrieve", "rerank"}, "rerank": {"retrieve"}, "retrieve": {"embed"}}
print(list(TopologicalSorter(steps).static_order()))
```

<!-- output -->
```text
['embed', 'retrieve', 'rerank', 'answer']
```
<!-- /output -->

dict 的 value 是「這一步要等哪些步驟先做完」。有環時 `static_order()` 會丟 `graphlib.CycleError`。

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

### 解法

**最直覺：list 存所有的字**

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

**解法：每個節點一個 dict**（面試的主解）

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

<details>
<summary>容易看錯的地方</summary>

- `search` 要整個字**被放進去過**，`starts_with` 只要是某個字的開頭就算。`"app"` 是 `"apple"` 的字首，但在 `"app"` 本身被放進去之前，`search("app")` 是 `False`。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 只有小寫英文字母嗎？ | 只有 a–z 時可以用長度 26 的 list 當 children；用 dict 什麼字元都能放 | 用 dict |
| 會放空字串嗎？ | `insert("")` 會把根節點標成結尾 | 不會 |
| 要支援刪除嗎？ | 刪除要把沒用到的節點清掉，比較麻煩 | 不用 |

</details>

<details>
<summary>規律與做法</summary>

- Trie 是一棵樹，每往下走一層就是多一個字元；從根往下走過的字元連起來就是字首。**共用字首的字共用同一段路**。
- 每個節點記兩件事：`children`（dict：下一個字元 → 子節點）、`is_end`（走到這裡是不是剛好一個字）。
- `insert`：沿著字元往下走，沒有路就開一個新節點，最後一個節點標成結尾。
- `search` 和 `starts_with` 都先沿著字元往下走（`_find`），走不下去就是 `False`。走完之後，`search` 還要看結尾記號，`starts_with` 不用。
- 最直覺的 list 版每次查都要跟所有的字比；Trie 查詢只跟字的長度有關，跟放了幾個字無關。

把 `"app"`、`"apple"`、`"bat"` 放進去之後，樹長這樣（每一層縮排一格）：

```python
def show(node, depth=0):
    for ch, child in sorted(node.children.items()):
        print("  " * depth + ch + ("（結尾）" if child.is_end else ""))
        show(child, depth + 1)

trie = Trie()
for w in ["app", "apple", "bat"]:
    trie.insert(w)
show(trie)
```

<!-- output -->
```text
a
  p
    p（結尾）
      l
        e（結尾）
b
  a
    t（結尾）
```
<!-- /output -->

`"app"` 和 `"apple"` 共用前三個節點，第二個 `p` 標成結尾，所以 `search("app")` 是 `True`；`a`、`ap` 沒有結尾記號，所以 `search("ap")` 是 `False`，但 `starts_with("ap")` 是 `True`。

</details>

<details>
<summary>複雜度</summary>

L 是字（或字首）的長度，N 是放進去的字數。

| 寫法 | `insert` | `search`、`starts_with` | 空間 |
|---|---|---|---|
| list | O(1) | O(N × L) | 所有字的總長度 |
| Trie | O(L) | O(L) | 最多是所有字的總長度（共用字首會省一些） |

**一句話怎麼講**：「每個操作只沿著字元往下走 L 步，時間 O(L)，跟存了多少字無關；空間最多是所有字元的總數，有共用字首時更少。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：`search` 沒有檢查結尾記號**

```python
def search_no_end(trie, word):
    node = trie
    for ch in word:
        if ch not in node.children:
            return False
        node = node.children[ch]
    return True

trie = Trie()
trie.insert("apple")
print(search_no_end(trie, "app"), trie.search("app"))
```

<!-- output -->
```text
True False
```
<!-- /output -->

沒看 `is_end`，`search` 就變成了 `starts_with`：`"app"` 只是字首，卻回傳 `True`。

**錯誤 2：`children` 寫在 class 底下，所有節點共用**

```python
class TrieShared:
    children = {}

    def __init__(self):
        self.is_end = False

    def insert(self, word):
        node = self
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieShared()
            node = node.children[ch]
        node.is_end = True

t = TrieShared()
t.insert("ab")
print(sorted(t.children))
```

<!-- output -->
```text
['a', 'b']
```
<!-- /output -->

只放了 `"ab"`，根底下卻同時有 `a` 和 `b`：寫在 class 底下（不在 `__init__` 裡）的 `children = {}` 只會建立一次，所有節點用的是同一個 dict，`b` 也被放到根底下，`starts_with("b")` 就會變成 `True`。每個節點的 dict 要在 `__init__` 裡用 `self.children = {}` 建，跟 `def f(memo={})` 是同一個坑。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：自動完成，列出所有以某個字首開頭的字？**

先走到字首的最後一個節點，再從那裡往下把所有結尾的字收集起來：

```python
def words_with_prefix(trie, prefix):
    node = trie._find(prefix)
    if node is None:
        return []
    result = []

    def collect(n, path):
        if n.is_end:
            result.append(path)
        for ch in sorted(n.children):
            collect(n.children[ch], path + ch)

    collect(node, prefix)
    return result

trie = Trie()
for w in ["apple", "app", "apply", "ape", "bat"]:
    trie.insert(w)
print(words_with_prefix(trie, "app"))
print(words_with_prefix(trie, "ap"), words_with_prefix(trie, "c"))
```

<!-- output -->
```text
['app', 'apple', 'apply']
['ape', 'app', 'apple', 'apply'] []
```
<!-- /output -->

**追問 2：不寫 Trie，排序後用二分搜尋可以嗎？**

可以。字排好之後，以某個字首開頭的字一定連在一起，用 `bisect` 找到第一個大於等於字首的位置，看它是不是這個字首開頭就好：

```python
import bisect

words = sorted(["apple", "app", "apply", "ape", "bat"])
i = bisect.bisect_left(words, "app")
print(words, i, words[i].startswith("app"))
```

<!-- output -->
```text
['ape', 'app', 'apple', 'apply', 'bat'] 1 True
```
<!-- /output -->

字的集合固定、只要判斷有沒有字首時，這樣就夠了（每次 O(L log N)）；常常要新增字、或要一路往下列出所有開頭相同的字時，Trie 比較方便。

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

### 解法

**用內建：`bin()`**

```python
def hamming_weight_bin(n):
    return bin(n).count("1")
```

**解法：`n & (n - 1)` 消掉最低的 1**（面試的主解）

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

**count_bits，最直覺：每個數各算一次**

```python
def count_bits_each(n):
    return [hamming_weight(i) for i in range(n + 1)]
```

**count_bits，解法：用 `i >> 1` 已經算好的答案**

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

<details>
<summary>容易看錯的地方</summary>

- 數的是**二進位**裡的 1，不是十進位寫出來的數字裡的 1：11 是 `1011`，有 3 個 1（見錯誤 1）。
- `count_bits(n)` 回傳 0 到 n，共 n + 1 個，第 0 格是 0。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| n 會是負數嗎？ | Python 的整數沒有固定位數，負數丟進迴圈停不下來（見錯誤 2）；LeetCode 給的是 32 位元的無號整數 | n >= 0 |
| 可以用 `bin()` 或 `int.bit_count()` 嗎？ | 可以的話一行就好；不行才是在考位元運算 | 兩種都寫 |

</details>

<details>
<summary>規律與做法</summary>

三個位元運算子：

- `a & b`：逐位 AND，兩邊都是 1 的位才是 1。`n & 1` 就是最低的那一位（等於 `n % 2`）。
- `n >> 1`：整個往右移一位，最低位被丟掉（等於 `n // 2`）。
- `n - 1` 會把 n **最低的那個 1 變成 0**，它右邊的 0 全部變成 1；再跟 n 做 `&`，右邊那些位都對不上，結果剛好是 n 消掉最低的那個 1：

```python
n = 12
print(bin(n), bin(n - 1), bin(n & (n - 1)))
print(bin(13), bin(13 >> 1), 13 & 1)
```

<!-- output -->
```text
0b1100 0b1011 0b1000
0b1101 0b110 1
```
<!-- /output -->

12 是 `1100`，12 - 1 是 `1011`，`&` 起來是 `1000`，最低的那個 1 不見了。13 是 `1101`，右移一位是 `110`（6），最低位是 1。

- **`hamming_weight`**：一直做 `n &= n - 1`，每次消掉一個 1，消到 0 為止，做了幾次就有幾個 1。迴圈次數等於 1 的個數，不是位數。
- **`count_bits`**：i 去掉最低位就是 `i >> 1`，它比 i 小，答案已經算好了；i 的 1 的個數 = `i >> 1` 的個數 + 最低位是不是 1（`i & 1`）。從小算到大，每格 O(1)，跟第 2 章「用前面的答案算後面」是同一個想法。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| `bin(n).count("1")` | O(log n)（n 有 log n 位） | O(log n)（字串） |
| `n & (n - 1)` | O(1 的個數)，最多 O(log n) | O(1) |
| `count_bits` 每個各算 | O(n log n) | O(n)（結果本身） |
| `count_bits` 用 `i >> 1` | O(n) | O(n)（結果本身） |

**一句話怎麼講**：「`n & (n - 1)` 每次消掉一個 1，迴圈只跑 1 的個數那麼多次；`count_bits` 用 `i >> 1` 已經算好的答案，每格 O(1)，整體 O(n)。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：數十進位的字元**

```python
print(str(11).count("1"), hamming_weight(11))
```

<!-- output -->
```text
2 3
```
<!-- /output -->

`str(11)` 是 `"11"`，數到的是十進位的兩個 1；要的是二進位 `1011` 裡的 3 個 1。

**錯誤 2：負數直接丟進迴圈**

```python
n = -8
for _ in range(4):
    print(n, end=" ")
    n &= n - 1
print()
print(hamming_weight(-8 & 0xFFFFFFFF))
```

<!-- output -->
```text
-8 -16 -32 -64
29
```
<!-- /output -->

Python 的負數前面可以想成有無限多個 1，`n & (n - 1)` 永遠消不完，`while n:` 停不下來（這裡只跑 4 次）。題目如果是 32 位元的整數，先用 `n & 0xFFFFFFFF` 轉成 32 位元的無號整數再算。

**錯誤 3：`+` 和 `&` 沒加括號**

```python
def count_bits_no_paren(n):
    bits = [0] * (n + 1)
    for i in range(1, n + 1):
        bits[i] = bits[i >> 1] + i & 1
    return bits

print(count_bits_no_paren(5), count_bits(5))
```

<!-- output -->
```text
[0, 1, 1, 0, 1, 0] [0, 1, 1, 2, 1, 2]
```
<!-- /output -->

`&` 的優先順序比 `+` 低，`bits[i >> 1] + i & 1` 會被當成 `(bits[i >> 1] + i) & 1`，結果只剩 0 和 1。位元運算混著加減乘除時，一律加括號。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：有內建的方法嗎？**

Python 3.10 之後，整數有 `bit_count()`：

```python
print((11).bit_count(), (255).bit_count())
```

<!-- output -->
```text
3 8
```
<!-- /output -->

面試時先問能不能用；不能用才寫 `n & (n - 1)`。

**追問 2：判斷 n 是不是 2 的次方？**

2 的次方的二進位只有一個 1，消掉之後就是 0：`n > 0 and (n & (n - 1)) == 0`。

```python
def is_power_of_two(n):
    return n > 0 and (n & (n - 1)) == 0

print([n for n in range(20) if is_power_of_two(n)])
print([n for n in range(20) if n > 0 and n & (n - 1) == 0])
```

<!-- output -->
```text
[1, 2, 4, 8, 16]
[1, 2, 4, 8, 16]
```
<!-- /output -->

兩行結果一樣：在 Python 裡 `&` 比 `==` 先算，不加括號也對。但在 C、Java、JavaScript 裡是 `==` 先算，不加括號就錯了；跟錯誤 3 一樣，位元運算一律加括號最保險。

</details>
