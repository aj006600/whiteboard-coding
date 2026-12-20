"""11.3 二元搜尋樹的搜尋和插入【加分】

二元搜尋樹（BST）：每個節點左子樹的值都比它小，右子樹的值都比它大。
1. 搜尋：回傳值等於 val 的節點（以它為根的子樹），找不到回傳 None。（LeetCode 700）
2. 插入：把 val 放進 BST，維持 BST 的規則，回傳根節點。val 原本不在樹裡。（LeetCode 701）

範例：
          4
        ┌─┴─┐
        2   7
      ┌─┴─┐
      1   3

    搜尋 2 → 節點 2（子樹的中序是 [1, 2, 3]）
    搜尋 5 → None
    插入 5 → 5 變成 7 的左小孩，中序是 [1, 2, 3, 4, 5, 7]
"""

from solutions.ch11_01_tree_traversal import TreeNode, inorder  # 11.1 的節點和中序走訪


# 搜尋，解法一：遞迴，比根小往左、比根大往右
def search_bst(root, val):
    if root is None or root.val == val:
        return root
    if val < root.val:
        return search_bst(root.left, val)
    return search_bst(root.right, val)


# 搜尋，解法二：迴圈，一路往下走
def search_bst_iterative(root, val):
    node = root
    while node and node.val != val:
        node = node.left if val < node.val else node.right
    return node


# 插入：遞迴走到空的位置放新節點，回傳值接回父節點
def insert_bst(root, val):
    if root is None:
        return TreeNode(val)
    if val < root.val:
        root.left = insert_bst(root.left, val)
    else:
        root.right = insert_bst(root.right, val)
    return root
