"""4.4 判斷兩個字串是否為相同字母重排【常考】

判斷 a 和 b 是不是用完全一樣的字元（每個字元的個數也一樣）排出來的，
也就是 anagram。大小寫視為不同字元。

範例：
    a = "listen", b = "silent" → True
    a = "rat", b = "car" → False
    a = "aab", b = "abb" → False（字母種類一樣，但個數不同）
    a = "", b = "" → True

變化題（同一個檔案）：
    group_anagrams_sorted：把一串小寫單字裡互為 anagram 的分在同一組，組照第一次出現的順序

講義：04-strings.md
自我檢查：python3 scripts/check.py ch04_04
"""


def is_anagram_sorted(a, b):
    """解法一：排序之後應該一模一樣"""


def is_anagram_count(a, b):
    """解法二：用 a 數每個字元的次數，再用 b 一個一個扣回去"""


def group_anagrams_sorted(words):
    """變化題：字母重排分組，排序後的字串當 dict 的 key"""
