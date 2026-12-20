"""12.5 前 k 大的數【加分】

1. 回傳 nums 裡第 k 大的數；重複的值各算一次。1 <= k <= len(nums)。（LeetCode 215）
2. 回傳 nums 裡最大的 k 個數，由大到小。

範例：
    nums = [3, 2, 1, 5, 6, 4]，k = 2               → 第 2 大是 5
    nums = [3, 2, 3, 1, 2, 4, 5, 5, 6]，k = 4      → 第 4 大是 4（6、5、5、4）
    nums = [3, 2, 1, 5, 6, 4]，k = 3               → 前 3 大是 [6, 5, 4]
"""

import heapq


# 最直覺：由大到小排序，拿第 k 個
def kth_largest_sort(nums, k):
    return sorted(nums, reverse=True)[k - 1]


# 解法：大小為 k 的 min-heap，超過 k 個就丟掉最小的，堆頂就是第 k 大
def kth_largest_heap(nums, k):
    heap = []
    for x in nums:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]


# 前 k 大：用內建的 heapq.nlargest（裡面也是大小為 k 的 heap）
def top_k_largest(nums, k):
    return heapq.nlargest(k, nums)
