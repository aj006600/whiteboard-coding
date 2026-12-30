"""7.3 合併區間【常考】

intervals 是一串 [start, end]，把有重疊的區間合併，回傳合併後、照起點排好的新 list。
只碰到邊的（[1, 4] 和 [4, 5]）也算重疊。（LeetCode 56）

範例：
    [[1, 3], [2, 6], [8, 10], [15, 18]] → [[1, 6], [8, 10], [15, 18]]
    [[1, 4], [4, 5]] → [[1, 5]]
    [[1, 4], [2, 3]] → [[1, 4]]（整段被包住）
    [] → []

變化題（同一個檔案）：
    can_attend_all：meetings 是一串 [start, end]（[1, 5] 和 [5, 10] 不衝突），能不能參加全部的會議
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


# 變化題：會議室，照開始時間排序後檢查相鄰兩場
def can_attend_all(meetings):
    meetings = sorted(meetings)
    for i in range(1, len(meetings)):
        if meetings[i][0] < meetings[i - 1][1]:
            return False
    return True
