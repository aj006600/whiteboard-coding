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
"""


# 最直覺：用 list 存所有的字，查的時候一個一個比
class TrieList:
    def __init__(self):
        self.words = []

    def insert(self, word):
        self.words.append(word)

    def search(self, word):
        return word in self.words

    def starts_with(self, prefix):
        return any(w.startswith(prefix) for w in self.words)


# 解法：每個節點用 dict 存「下一個字元 → 子節點」，再記這裡是不是一個字的結尾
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
