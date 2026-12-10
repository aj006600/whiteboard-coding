# 第 9 章 加分題【加分】

> **一句話重點**：反轉 linked list 靠三個指標，每一步「先存下一個、把箭頭轉向、一起往前走」；二元樹的前序、中序、後序只差在**根放在哪裡**；排列就是「先選第一個，剩下的交給遞迴」。這章點到為止，講得出概念、寫得出短程式就夠了。

這章的題目在入門白板題比較少見。真的出現時，主管通常是想看你懂不懂**指標**和**遞迴**這兩個觀念，不會要求最佳解。準備方式：

1. 每題讀過一次，能用自己的話講出第 4 部分「規律與做法」。
2. 每題的程式自己寫一次，跑過 `python3 scripts/check.py ch09`。
3. 追問看過就好，不用背。

| # | 題目 | 優先級 | 一句話 |
|---|---|---|---|
| 9.1 | [反轉 linked list](#91-反轉-linked-list加分) | 【加分】 | `prev`、`curr`、`nxt` 三個指標：先存 `curr.next`，再讓 `curr.next = prev`，兩個指標一起往前；最後 `prev` 是新的頭 |
| 9.2 | [二元樹的走訪](#92-二元樹的走訪加分) | 【加分】 | 前序根左右、中序左根右、後序左右根，遞迴只差 `[root.val]` 放的位置；層序用 queue |
| 9.3 | [排列組合的遞迴](#93-排列組合的遞迴加分) | 【加分】 | 每個位置輪流放還沒用過的數字，剩下的遞迴；共 n! 種，時間 O(n × n!) |

---

## 9.1 反轉 linked list【加分】

<!-- solution: ch09_01_reverse_linked_list -->

> 練習：[`practice/ch09_01_reverse_linked_list.py`](practice/ch09_01_reverse_linked_list.py) · 自我檢查：`python3 scripts/check.py ch09_01`

### 1. 題目

給一條 singly linked list 的頭節點 `head`，把整條 list 反轉，回傳新的頭節點。

| 輸入 | 輸出 |
|---|---|
| `1 → 2 → 3` | `3 → 2 → 1` |
| `None`（空的 list） | `None` |
| `7`（只有一個節點） | `7` |

節點的定義（LeetCode 也是這樣給）。`__repr__` 只是為了 `print` 時看得到整條 list，面試時不用寫：

```python
class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

    def __repr__(self):
        vals = []
        node = self
        while node:
            vals.append(str(node.val))
            node = node.next
        return " → ".join(vals)
```

```python
head = ListNode(1, ListNode(2, ListNode(3)))
print(head)
print(head.val, head.next.val, head.next.next.val, head.next.next.next)
```

<!-- output -->
```text
1 → 2 → 3
1 2 3 None
```
<!-- /output -->

### 2. 開口先確認

**容易看錯的地方**：要回傳的是**新的頭**（原本的尾巴），不是原本的 `head`。

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 單向還是雙向？ | 雙向的每個節點還有 `prev` 要改 | 單向 |
| 可以直接改原本的節點，還是要建一條新的？ | 決定能不能原地反轉 | 可以原地改 |
| 空的 list 怎麼表示？ | `head` 是 `None` 時不能去拿 `.next` | `None`，回傳 `None` |

### 3. 小數字手算

手算時畫兩段：`prev` 是**已經反轉好**的部分，`curr` 是**還沒處理**的部分。每一次從 `curr` 的最前面拿一個節點，接到 `prev` 的最前面：

```python
head = ListNode(1, ListNode(2, ListNode(3)))
prev, curr = None, head
print("開始    prev =", prev, "   curr =", curr)
step = 1
while curr:
    nxt = curr.next
    curr.next = prev
    prev, curr = curr, nxt
    print(f"第 {step} 次  prev = {prev}   curr = {curr}")
    step += 1
```

<!-- output -->
```text
開始    prev = None    curr = 1 → 2 → 3
第 1 次  prev = 1   curr = 2 → 3
第 2 次  prev = 2 → 1   curr = 3
第 3 次  prev = 3 → 2 → 1   curr = None
```
<!-- /output -->

節點數 = 搬幾次。`curr` 變成 `None` 時全部搬完，`prev` 就是答案。

### 4. 規律與做法

每一步固定四個動作，**順序不能換**：

| 順序 | 程式 | 白話 |
|---|---|---|
| 1 | `nxt = curr.next` | 先記住下一個，不然箭頭一改就找不到後面了 |
| 2 | `curr.next = prev` | 箭頭轉向，指回前一個 |
| 3 | `prev = curr` | 「已反轉好」的部分多了 `curr` |
| 4 | `curr = nxt` | 往下一個走 |

- **最直覺的做法**：把值全部倒進 Python list，再倒著建一條新的 linked list。好懂，但要 O(n) 額外空間，而且建了新節點；如果面試官要求原地反轉就不行。
- **遞迴的想法**：先把 `head` 後面那段反轉好，這時 `head.next` 變成那段的尾巴，再讓它指回 `head`（`head.next.next = head`），最後把 `head.next` 設成 `None`。

### 5. 程式

**最直覺：倒進 list 再重建**

```python
def reverse_list_copy(head):
    vals = []
    while head:
        vals.append(head.val)
        head = head.next
    new_head = None
    for v in vals:
        new_head = ListNode(v, new_head)
    return new_head
```

每次把新節點放在最前面，照 1、2、3 的順序放，最後就是 3 → 2 → 1。

**解法一：迴圈，原地把箭頭轉向**（面試的主解）

```python
def reverse_list_iterative(head):
    prev = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev
```

**解法二：遞迴**

```python
def reverse_list_recursive(head):
    if head is None or head.next is None:
        return head
    new_head = reverse_list_recursive(head.next)
    head.next.next = head
    head.next = None
    return new_head
```

呼叫樹（參數是呼叫當下的樣子，回傳值是最後的樣子）。每一層回傳的都是同一個節點 3，也就是新的頭：

<!-- gen: calls(reverse_list_recursive(ListNode(1, ListNode(2, ListNode(3))))) -->

```text
reverse_list_recursive(1 → 2 → 3) → 3 → 2 → 1
└── reverse_list_recursive(2 → 3) → 3 → 2 → 1
    └── reverse_list_recursive(3) → 3 → 2 → 1

共呼叫 3 次
```

<!-- /gen -->

```python
print(reverse_list_copy(ListNode(1, ListNode(2, ListNode(3)))))
print(reverse_list_iterative(ListNode(1, ListNode(2, ListNode(3)))))
print(reverse_list_recursive(ListNode(1, ListNode(2, ListNode(3)))))
print(reverse_list_iterative(None), reverse_list_iterative(ListNode(7)))
```

<!-- output -->
```text
3 → 2 → 1
3 → 2 → 1
3 → 2 → 1
None 7
```
<!-- /output -->

### 6. 逐行追蹤

`reverse_list_iterative(1 → 2 → 3)`。每一欄顯示從那個指標開始往後看到的整段 list：

<!-- gen: trace(reverse_list_iterative(ListNode(1, ListNode(2, ListNode(3)))), show=["prev", "curr", "nxt"]) -->

| 步驟 | 行 | 這一行 | 結果 | prev | curr | nxt |
|---|---|---|---|---|---|---|
| 1 | 2 | `prev = None` |  | None |  |  |
| 2 | 3 | `curr = head` |  | None | 1 → 2 → 3 |  |
| 3 | 4 | `while curr:` | True | None | 1 → 2 → 3 |  |
| 4 | 5 | `nxt = curr.next` |  | None | 1 → 2 → 3 | 2 → 3 |
| 5 | 6 | `curr.next = prev` |  | None | 1 | 2 → 3 |
| 6 | 7 | `prev = curr` |  | 1 | 1 | 2 → 3 |
| 7 | 8 | `curr = nxt` |  | 1 | 2 → 3 | 2 → 3 |
| 8 | 4 | `while curr:` | True | 1 | 2 → 3 | 2 → 3 |
| 9 | 5 | `nxt = curr.next` |  | 1 | 2 → 3 | 3 |
| 10 | 6 | `curr.next = prev` |  | 1 | 2 → 1 | 3 |
| 11 | 7 | `prev = curr` |  | 2 → 1 | 2 → 1 | 3 |
| 12 | 8 | `curr = nxt` |  | 2 → 1 | 3 | 3 |
| 13 | 4 | `while curr:` | True | 2 → 1 | 3 | 3 |
| 14 | 5 | `nxt = curr.next` |  | 2 → 1 | 3 | None |
| 15 | 6 | `curr.next = prev` |  | 2 → 1 | 3 → 2 → 1 | None |
| 16 | 7 | `prev = curr` |  | 3 → 2 → 1 | 3 → 2 → 1 | None |
| 17 | 8 | `curr = nxt` |  | 3 → 2 → 1 | None | None |
| 18 | 4 | `while curr:` | False | 3 → 2 → 1 | None | None |
| 19 | 9 | `return prev` | 3 → 2 → 1 | 3 → 2 → 1 | None | None |

<!-- /gen -->

看第 5 步：`curr.next = prev` 之後，`curr` 那一欄從 `1 → 2 → 3` 變成 `1`，因為節點 1 的箭頭已經指向 `None`，後面那段只剩 `nxt` 還記得。

### 7. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 倒進 list 再重建 | O(n) | O(n)（list 和新節點） |
| 迴圈 | O(n) | O(1)（只有三個指標） |
| 遞迴 | O(n) | O(n)（遞迴深度 n） |

**一句話怎麼講**：「每個節點只處理一次，時間 O(n)；迴圈版只用三個指標，空間 O(1)。」

### 8. 常見錯誤

**錯誤 1：沒先存下一個就改箭頭**

```python
def reverse_lost_next(head):
    prev = None
    curr = head
    while curr:
        curr.next = prev
        prev = curr
        curr = curr.next
    return prev

print(reverse_lost_next(ListNode(1, ListNode(2, ListNode(3)))))
```

<!-- output -->
```text
1
```
<!-- /output -->

`curr.next = prev` 之後，`curr.next` 已經是 `None`，後面的 2、3 找不回來，迴圈只跑一圈。

**錯誤 2：回傳 `curr` 而不是 `prev`**

```python
def reverse_return_curr(head):
    prev = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return curr

print(reverse_return_curr(ListNode(1, ListNode(2, ListNode(3)))))
```

<!-- output -->
```text
None
```
<!-- /output -->

迴圈結束的條件就是 `curr` 變成 `None`，所以它一定是 `None`。

**錯誤 3：遞迴版忘了 `head.next = None`**

```python
def reverse_keep_old_next(head):
    if head is None or head.next is None:
        return head
    new_head = reverse_keep_old_next(head.next)
    head.next.next = head
    return new_head

node = reverse_keep_old_next(ListNode(1, ListNode(2, ListNode(3))))
for _ in range(7):
    print(node.val, end=" ")
    node = node.next
print()
```

<!-- output -->
```text
3 2 1 2 1 2 1
```
<!-- /output -->

原本的頭（節點 1）還指著 2，2 又指回 1，變成一個環，整條 list 走不完（這裡只走 7 步就停）。直接 `print` 這條 list 會停不下來。

### 9. 追問與變化題

**追問 1：list 很長時遞迴版會怎樣？**

<details>
<summary>答案</summary>

遞迴深度是 n，超過 Python 的遞迴深度上限（預設 1000）就會報錯：

<!-- verify: error RecursionError -->

```python
head = None
for v in range(5000, 0, -1):
    head = ListNode(v, head)
print(reverse_list_recursive(head))
```

<!-- output -->
```text
RecursionError: maximum recursion depth exceeded
```
<!-- /output -->

迴圈版沒有這個問題：

```python
head = None
for v in range(5000, 0, -1):
    head = ListNode(v, head)
new_head = reverse_list_iterative(head)
print(new_head.val, new_head.next.val)
```

<!-- output -->
```text
5000 4999
```
<!-- /output -->

</details>

**追問 2：怎麼找 linked list 的中間節點？**

<details>
<summary>答案</summary>

快慢指標：`slow` 一次走一步、`fast` 一次走兩步，`fast` 走到底時 `slow` 剛好在中間。

```python
def middle_node(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow

print(middle_node(ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5)))))).val)
print(middle_node(ListNode(1, ListNode(2, ListNode(3, ListNode(4))))).val)
```

<!-- output -->
```text
3
3
```
<!-- /output -->

偶數個節點時回傳的是中間偏右的那一個。

</details>

### 10. 開場三句

這題我會用三個指標，prev 代表已經反轉好的部分，curr 是現在要處理的節點，每一步先把 curr 的下一個存起來，再把 curr 的箭頭轉向 prev，然後兩個一起往前走。我先確認一下，這是單向的 linked list，可以直接改原本的節點，空的 list 就回傳 None，對嗎？等 curr 走到 None，prev 就是新的頭，時間 O(n)，空間只用三個指標是 O(1)。

---

## 9.2 二元樹的走訪【加分】

<!-- solution: ch09_02_tree_traversal -->

> 練習：[`practice/ch09_02_tree_traversal.py`](practice/ch09_02_tree_traversal.py) · 自我檢查：`python3 scripts/check.py ch09_02`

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

**容易看錯的地方**：「前、中、後」指的是**根**在什麼時候記下來，左子樹永遠在右子樹前面。

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 要哪一種順序？ | 四種結果都不同 | 照題目說的；沒說就先問 |
| 回傳 list 還是印出來？ | 輸出格式不同 | 回傳 list |
| 空樹回傳什麼？ | 遞迴的終止條件 | `[]` |
| 樹會很深嗎？ | 遞迴深度等於樹的高度 | 不會超過遞迴上限 |

### 3. 小數字手算

把走訪想成「沿著樹的外圍繞一圈」，每個節點會經過三次：剛到的時候、左邊走完回來、右邊也走完。三種順序就是在不同的那一次記下來：

```python
root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
first, second, third = [], [], []

def walk(node, depth):
    if node is None:
        return
    pad = "    " * depth
    print(pad + f"{node.val} 剛到")
    first.append(node.val)
    walk(node.left, depth + 1)
    print(pad + f"{node.val} 左邊走完")
    second.append(node.val)
    walk(node.right, depth + 1)
    print(pad + f"{node.val} 右邊也走完")
    third.append(node.val)

walk(root, 0)
print("剛到就記（前序）：", first)
print("左邊走完才記（中序）：", second)
print("兩邊都走完才記（後序）：", third)
```

<!-- output -->
```text
1 剛到
    2 剛到
        4 剛到
        4 左邊走完
        4 右邊也走完
    2 左邊走完
        5 剛到
        5 左邊走完
        5 右邊也走完
    2 右邊也走完
1 左邊走完
    3 剛到
    3 左邊走完
    3 右邊也走完
1 右邊也走完
剛到就記（前序）： [1, 2, 4, 5, 3]
左邊走完才記（中序）： [4, 2, 5, 1, 3]
兩邊都走完才記（後序）： [4, 5, 2, 3, 1]
```
<!-- /output -->

層序不是繞圈，而是**一層一層橫著掃**：第 1 層是 1，第 2 層是 2、3，第 3 層是 4、5。

### 4. 規律與做法

三種深度優先的走訪，遞迴只差 `[root.val]` 放在哪裡，終止條件都是「空節點回傳 `[]`」：

| 走訪 | 回傳 |
|---|---|
| 前序 | `[root.val] + 左 + 右` |
| 中序 | `左 + [root.val] + 右` |
| 後序 | `左 + 右 + [root.val]` |

層序要「先看到的先處理」，用 queue（先進先出）：從前面拿出一個節點、記下它的值、把它的左右小孩放到 queue 後面，直到 queue 空了。

### 5. 程式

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

### 6. 逐行追蹤

遞迴的三種走訪，看第 3 部分「繞一圈」的輸出就是它們的執行順序。這裡追蹤 `level_order`，只列出從 queue 拿出節點和放進小孩的那幾行（`queue` 欄只顯示節點的值）：

<!-- gen: trace(level_order(TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))), show=["node.val", "[n.val for n in queue]", "result"], lines=["node = queue.popleft()", "queue.append(node.left)", "queue.append(node.right)"]) -->

| 步驟 | 行 | 這一行 | 結果 | node.val | [n.val for n in queue] | result |
|---|---|---|---|---|---|---|
| 1 | 7 | `node = queue.popleft()` |  | 1 | [] | [] |
| 2 | 10 | `queue.append(node.left)` |  | 1 | [2] | [1] |
| 3 | 12 | `queue.append(node.right)` |  | 1 | [2, 3] | [1] |
| 4 | 7 | `node = queue.popleft()` |  | 2 | [3] | [1] |
| 5 | 10 | `queue.append(node.left)` |  | 2 | [3, 4] | [1, 2] |
| 6 | 12 | `queue.append(node.right)` |  | 2 | [3, 4, 5] | [1, 2] |
| 7 | 7 | `node = queue.popleft()` |  | 3 | [4, 5] | [1, 2] |
| 8 | 7 | `node = queue.popleft()` |  | 4 | [5] | [1, 2, 3] |
| 9 | 7 | `node = queue.popleft()` |  | 5 | [] | [1, 2, 3, 4] |

<!-- /gen -->

queue 永遠是「上一層剩下的」接著「下一層的」，所以拿出來的順序剛好一層一層。

### 7. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 前序、中序、後序（遞迴） | O(n)，每個節點走一次 | O(h)，h 是樹高；最差（一條直線）是 O(n) |
| 層序（queue） | O(n) | O(w)，w 是最寬那層的節點數，最差 O(n) |

**一句話怎麼講**：「每個節點只拜訪一次，時間 O(n)；遞迴的空間是樹的高度，層序的空間是最寬那一層。」

> 嚴格說，這裡用 `+` 串接 list 每層都會複製一次，最差會到 O(n × h)。要嚴格 O(n)，就傳同一個 list 進去 `append`（見追問 1 的寫法），面試時提一句就好。

### 8. 常見錯誤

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

### 9. 追問與變化題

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

### 10. 開場三句

前序、中序、後序的差別只在根什麼時候記下來，前序是根左右，中序是左根右，後序是左右根，三種都用遞迴寫，空的節點回傳空的 list。我先確認一下，要回傳的是值的 list，空樹回傳空 list，而且樹不會深到超過遞迴上限，對嗎？如果要一層一層走，我會改用 queue 做 BFS，每次從前面拿出一個節點，再把它的左右小孩放到後面。

---

## 9.3 排列組合的遞迴【加分】

<!-- solution: ch09_03_permutations -->

> 練習：[`practice/ch09_03_permutations.py`](practice/ch09_03_permutations.py) · 自我檢查：`python3 scripts/check.py ch09_03`

### 1. 題目

給一個沒有重複數字的 list，回傳所有排列（順序不同算不同）。

| 輸入 | 輸出 |
|---|---|
| `[1, 2, 3]` | `[[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]` |
| `[1]` | `[[1]]` |
| `[]` | `[[]]`（什麼都不放，也算一種排法） |

### 2. 開口先確認

**容易看錯的地方**：排列是「順序不同算不同」（12 和 21 是兩種）；組合是「只看選了哪些」（12 和 21 是同一種）。

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 數字會重複嗎？ | 有重複時要去掉一樣的排列（見追問 1） | 不會重複 |
| 回傳的順序有規定嗎？ | 決定要不要排序 | 沒有規定 |
| 可以用 `itertools` 嗎？ | 可以的話一行就好 | 兩種都寫 |
| 空的 list 回傳什麼？ | `[[]]` 和 `[]` 意思不同 | `[[]]` |

### 3. 小數字手算

`[1, 2, 3]`：先決定第一個位置放誰，有 3 種選法；剩下兩個數字的排列，各有 2 種。

<!-- gen: table((["第一個放", "剩下的數字", "剩下的所有排列", "接起來"], [[x, [y for y in [1, 2, 3] if y != x], permutations_recursive([y for y in [1, 2, 3] if y != x]), [[x] + p for p in permutations_recursive([y for y in [1, 2, 3] if y != x])]] for x in [1, 2, 3]])) -->

| 第一個放 | 剩下的數字 | 剩下的所有排列 | 接起來 |
|---|---|---|---|
| 1 | [2, 3] | [[2, 3], [3, 2]] | [[1, 2, 3], [1, 3, 2]] |
| 2 | [1, 3] | [[1, 3], [3, 1]] | [[2, 1, 3], [2, 3, 1]] |
| 3 | [1, 2] | [[1, 2], [2, 1]] | [[3, 1, 2], [3, 2, 1]] |

<!-- /gen -->

3 × 2 = 6 種。一般來說第一格有 n 種選法、第二格 n-1 種……，總共 n! 種，長得非常快：

<!-- gen: table((["n", "排列數"], [[n, len(permutations_builtin(list(range(n))))] for n in range(1, 8)])) -->

| n | 排列數 |
|---|---|
| 1 | 1 |
| 2 | 2 |
| 3 | 6 |
| 4 | 24 |
| 5 | 120 |
| 6 | 720 |
| 7 | 5040 |

<!-- /gen -->

### 4. 規律與做法

- **遞迴的想法**：輪流讓每個數字當第一個，剩下的數字交給遞迴排好，再把第一個接在每個結果前面。終止條件：剩 0 或 1 個數字時，只有一種排法。
- **回溯（backtracking）的想法**：用一個 `path` 一格一格往下放，`used` 記哪些數字用過了。放滿 n 個就記下一個答案；**遞迴回來之後把剛剛放的拿掉**，換下一個數字試。

### 5. 程式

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

### 6. 逐行追蹤

解法一的呼叫樹：

<!-- gen: calls(permutations_recursive([1, 2, 3])) -->

```text
permutations_recursive([1, 2, 3]) → [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
├── permutations_recursive([2, 3]) → [[2, 3], [3, 2]]
│   ├── permutations_recursive([3]) → [[3]]
│   └── permutations_recursive([2]) → [[2]]
├── permutations_recursive([1, 3]) → [[1, 3], [3, 1]]
│   ├── permutations_recursive([3]) → [[3]]   ← 重複
│   └── permutations_recursive([1]) → [[1]]
└── permutations_recursive([1, 2]) → [[1, 2], [2, 1]]
    ├── permutations_recursive([2]) → [[2]]   ← 重複
    └── permutations_recursive([1]) → [[1]]   ← 重複

共呼叫 10 次，其中 3 次的參數之前已經算過
```

<!-- /gen -->

標「重複」的是同樣的剩下數字被排了不只一次。可以記憶化，但排列的數量本來就是 n!，省不了多少，面試不用優化這裡。

解法二的 `path` 怎麼變，用 `[1, 2]` 把每次放入、拿出都印出來：

```python
def show_backtrack(nums):
    path = []
    used = [False] * len(nums)

    def backtrack(depth):
        if len(path) == len(nums):
            print("    " * depth + f"完成 {path}")
            return
        for i in range(len(nums)):
            if used[i]:
                continue
            used[i] = True
            path.append(nums[i])
            print("    " * depth + f"放入 {nums[i]} → {path}")
            backtrack(depth + 1)
            path.pop()
            used[i] = False
            print("    " * depth + f"拿出 {nums[i]} → {path}")

    backtrack(0)

show_backtrack([1, 2])
```

<!-- output -->
```text
放入 1 → [1]
    放入 2 → [1, 2]
        完成 [1, 2]
    拿出 2 → [1]
拿出 1 → []
放入 2 → [2]
    放入 1 → [2, 1]
        完成 [2, 1]
    拿出 1 → [2]
拿出 2 → []
```
<!-- /output -->

### 7. 複雜度

共 n! 個排列，每個長度 n，所以時間 O(n × n!)；除了輸出之外，遞迴深度、`path`、`used` 都是 O(n)。

**一句話怎麼講**：「排列有 n 階乘種、每種長度 n，光輸出就要 O(n 乘 n 階乘)，所以沒辦法更快；額外空間是遞迴深度 O(n)。」

### 8. 常見錯誤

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

### 9. 追問與變化題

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

### 10. 開場三句

排列我會用遞迴來想，先決定第一個位置放誰，有 n 種選法，剩下的數字的所有排列交給遞迴，再把第一個數字接到每一個結果前面。我先確認一下，數字不會重複，回傳的順序沒有規定，而且要自己寫、不用 itertools，對嗎？排列總共有 n 階乘種，每一種長度是 n，所以時間是 O(n 乘 n 階乘)，光是輸出就要這麼多，沒辦法再更快。
