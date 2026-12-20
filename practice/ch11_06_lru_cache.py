"""11.6 LRU cache【加分】

實作一個容量固定的 cache，capacity >= 1：
    get(key)        有這個 key 就回傳它的值，沒有就回傳 -1
    put(key, value) 放入或更新 key；超過容量時，丟掉「最久沒被用過」的 key
get 和 put 都算「用過」。（LeetCode 146）

範例（capacity = 2）：
    put(1, 1)、put(2, 2)
    get(1) → 1          1 剛用過，現在最久沒用的是 2
    put(3, 3)           超過容量，丟掉 2
    get(2) → -1
    put(4, 4)           丟掉 1
    get(1) → -1、get(3) → 3、get(4) → 4

講義：11-bonus.md
自我檢查：python3 scripts/check.py ch11_06
"""


class LRUCacheList:
    """最直覺：dict 存值，list 記使用順序（最久沒用的在最前面）"""

    def __init__(self, capacity):
        """capacity：最多存幾個 key"""

    def get(self, key):
        """有這個 key 就回傳它的值（並算成用過），沒有就回傳 -1"""

    def put(self, key, value):
        """放入或更新 key（算成用過）；超過容量就丟掉最久沒用的"""


class LRUCache:
    """解法：OrderedDict 記住順序，用過的移到最後面，最前面就是最久沒用的"""

    def __init__(self, capacity):
        """capacity：最多存幾個 key"""

    def get(self, key):
        """有這個 key 就回傳它的值（並算成用過），沒有就回傳 -1"""

    def put(self, key, value):
        """放入或更新 key（算成用過）；超過容量就丟掉最久沒用的"""
