import unittest

from tests.support import load

m = load("ch11_10_trie")
CLASSES = ["TrieList", "Trie"]


class TestTrie(unittest.TestCase):
    def test_leetcode_example(self):
        for name in CLASSES:
            with self.subTest(func=name):
                t = getattr(m, name)()
                t.insert("apple")
                self.assertIs(t.search("apple"), True)
                self.assertIs(t.search("app"), False)
                self.assertIs(t.starts_with("app"), True)
                t.insert("app")
                self.assertIs(t.search("app"), True)

    def test_shared_prefix(self):
        for name in CLASSES:
            with self.subTest(func=name):
                t = getattr(m, name)()
                for w in ["apple", "apply", "ape", "bat"]:
                    t.insert(w)
                self.assertEqual([t.search(w) for w in ["apple", "apply", "ape", "bat", "ap", "appl", "ba"]],
                                 [True, True, True, True, False, False, False])
                self.assertEqual([t.starts_with(p) for p in ["a", "ap", "appl", "b", "bat", "batt", "c"]],
                                 [True, True, True, True, True, False, False])

    def test_empty(self):
        for name in CLASSES:
            with self.subTest(func=name):
                t = getattr(m, name)()
                self.assertIs(t.search("a"), False)
                self.assertIs(t.starts_with("a"), False)


if __name__ == "__main__":
    unittest.main()
