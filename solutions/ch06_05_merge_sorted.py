"""6.5 合併兩個已排序的陣列【常考】

a 和 b 都已經由小到大排好，回傳合併後、一樣由小到大排好的新 list。

範例：
    a = [1, 3, 5], b = [2, 4, 6, 8] → [1, 2, 3, 4, 5, 6, 8]
    a = [], b = [1, 2] → [1, 2]
"""


# 用內建：接起來再排序
def merge_builtin(a, b):
    return sorted(a + b)


# 解法一：雙指標，每次拿兩邊比較小的那個
def merge_two_pointers(a, b):
    result = []
    i, j = 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    result.extend(a[i:])
    result.extend(b[j:])
    return result
