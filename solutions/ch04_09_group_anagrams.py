"""4.9 字母重排分組【常考】

給一串只有小寫英文字母的單字，把互為 anagram（用一模一樣的字母排出來）的單字分在同一組。
組的順序照「這組第一個單字出現的位置」，組內照原本的順序。（LeetCode 49）

範例：
    ["eat", "tea", "tan", "ate", "nat", "bat"] → [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
    [""] → [[""]]
    [] → []
"""


# 最直覺：每個單字跟已經有的組一個一個比（4.4 的排序比較）
def group_anagrams_compare(words):
    groups = []
    for w in words:
        found = False
        for g in groups:
            if sorted(g[0]) == sorted(w):
                g.append(w)
                found = True
                break
        if not found:
            groups.append([w])
    return groups


# 解法一：排序後的字串當 dict 的 key
def group_anagrams_sorted(words):
    groups = {}
    for w in words:
        key = "".join(sorted(w))
        if key not in groups:
            groups[key] = []
        groups[key].append(w)
    return list(groups.values())


# 解法二：26 個字母各出現幾次（轉成 tuple）當 key，不用排序
def group_anagrams_count(words):
    groups = {}
    for w in words:
        counts = [0] * 26
        for ch in w:
            counts[ord(ch) - ord("a")] += 1
        key = tuple(counts)
        if key not in groups:
            groups[key] = []
        groups[key].append(w)
    return list(groups.values())
