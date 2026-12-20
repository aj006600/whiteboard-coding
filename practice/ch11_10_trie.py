"""11.10 Trie（字首樹）【加分】

實作一個 Trie（LeetCode 208）：
    insert(word)         把 word 放進去
    search(word)         word 有沒有被完整放進去過
    starts_with(prefix)  有沒有任何放進去的字是 prefix 開頭

範例：
    insert("apple")
    search("apple") → True
    search("app") → False（只是字首，沒有完整放進去過）
    starts_with("app") → True
    insert("app")
    search("app") → True

講義：11-bonus.md
自我檢查：python3 scripts/check.py ch11_10
"""


class TrieList:
    """最直覺：用 list 存所有的字，查的時候一個一個比"""

    def __init__(self):
        """準備存字的 list"""

    def insert(self, word):
        """把 word 放進去"""

    def search(self, word):
        """word 有沒有被完整放進去過"""

    def starts_with(self, prefix):
        """有沒有任何放進去的字是 prefix 開頭"""


class Trie:
    """解法：每個節點用 dict 存「下一個字元 → 子節點」，再記這裡是不是一個字的結尾"""

    def __init__(self):
        """children：字元 → 子節點；is_end：這裡是不是一個字的結尾"""

    def insert(self, word):
        """沿著字元往下走，沒有路就開新節點，最後一個節點標成結尾"""

    def search(self, word):
        """走得完，而且最後一個節點是結尾"""

    def starts_with(self, prefix):
        """走得完就好，不用看結尾"""
