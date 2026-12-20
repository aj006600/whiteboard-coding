"""7.8 會議室【常考】

meetings 是一串 [start, end]，會議在 end 那一刻結束，所以 [1, 5] 和 [5, 10] 不衝突。

1. can_attend_all：一個人能不能參加全部的會議？（LeetCode 252）
2. min_meeting_rooms：最少要幾間會議室，才排得下全部的會議？（LeetCode 253）

範例：
    [[0, 30], [5, 10], [15, 20]] → 不能全參加；要 2 間
    [[7, 10], [2, 4]] → 可以；1 間
    [] → 可以；0 間

講義：07-search-sort.md
自我檢查：python3 scripts/check.py ch07_08
"""


def can_attend_all(meetings):
    """會議室 I：照開始時間排序，每一場都要在下一場開始前結束"""


def min_meeting_rooms(meetings):
    """會議室 II，解法一：開始、結束時間各自排序，兩個指標一起往後掃"""


def min_meeting_rooms_heap(meetings):
    """會議室 II，解法二：heap 放每間會議室的結束時間，最早結束的那間空了就拿來用"""
