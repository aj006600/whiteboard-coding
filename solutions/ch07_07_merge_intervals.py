"""7.7 合併區間【常考】

intervals 是一串 [start, end]，把有重疊的區間合併，回傳合併後、照起點排好的新 list。
只碰到邊的（[1, 4] 和 [4, 5]）也算重疊。（LeetCode 56）

範例：
    [[1, 3], [2, 6], [8, 10], [15, 18]] → [[1, 6], [8, 10], [15, 18]]
    [[1, 4], [4, 5]] → [[1, 5]]
    [[1, 4], [2, 3]] → [[1, 4]]（整段被包住）
    [] → []
"""


# 解法：照起點排序，走一次；跟結果最後一段重疊就合併，不重疊就新開一段
def merge_intervals(intervals):
    result = []
    for start, end in sorted(intervals):
        if result and start <= result[-1][1]:
            result[-1][1] = max(result[-1][1], end)
        else:
            result.append([start, end])
    return result
