import unittest

from tests.support import load

m = load("ch11_06_lru_cache")
CLASSES = ["LRUCacheList", "LRUCache"]


class TestLRUCache(unittest.TestCase):
    def test_leetcode_example(self):
        for name in CLASSES:
            with self.subTest(func=name):
                cache = getattr(m, name)(2)
                cache.put(1, 1)
                cache.put(2, 2)
                self.assertEqual(cache.get(1), 1)
                cache.put(3, 3)
                self.assertEqual(cache.get(2), -1)
                cache.put(4, 4)
                self.assertEqual([cache.get(1), cache.get(3), cache.get(4)], [-1, 3, 4])

    def test_get_counts_as_use(self):
        for name in CLASSES:
            with self.subTest(func=name):
                cache = getattr(m, name)(2)
                cache.put("a", 1)
                cache.put("b", 2)
                cache.get("a")
                cache.put("c", 3)
                self.assertEqual([cache.get("a"), cache.get("b"), cache.get("c")], [1, -1, 3])

    def test_update_existing_key(self):
        for name in CLASSES:
            with self.subTest(func=name):
                cache = getattr(m, name)(2)
                cache.put(1, 1)
                cache.put(2, 2)
                cache.put(1, 10)
                cache.put(3, 3)
                self.assertEqual([cache.get(1), cache.get(2), cache.get(3)], [10, -1, 3])

    def test_capacity_one(self):
        for name in CLASSES:
            with self.subTest(func=name):
                cache = getattr(m, name)(1)
                cache.put(1, 1)
                cache.put(2, 2)
                self.assertEqual([cache.get(1), cache.get(2)], [-1, 2])
                cache.put(2, 20)
                self.assertEqual(cache.get(2), 20)

    def test_missing_key(self):
        for name in CLASSES:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)(3).get(42), -1)


if __name__ == "__main__":
    unittest.main()
