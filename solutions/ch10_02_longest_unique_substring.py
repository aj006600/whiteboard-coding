"""10.2 最長不重複子字串【常考】

給一個字串 s，回傳「沒有重複字元的連續子字串」最長有多長。（LeetCode 3）

範例：
    "abcabcbb"  →  3（"abc"）
    "bbbbb"     →  1（"b"）
    "pwwkew"    →  3（"wke"；"pwke" 不連續，不算）
    ""          →  0
"""


# 最直覺：從每個起點往右延伸，遇到重複就停
def longest_unique_brute(s):
    best = 0
    for start in range(len(s)):
        seen = set()
        for ch in s[start:]:
            if ch in seen:
                break
            seen.add(ch)
        best = max(best, len(seen))
    return best


# 解法一：滑動視窗 + set，右邊的字元重複了，就從左邊一直移出，直到不重複
def longest_unique_set(s):
    seen = set()
    left = 0
    best = 0
    for right in range(len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left += 1
        seen.add(s[right])
        best = max(best, right - left + 1)
    return best


# 解法二：dict 記每個字元最後出現的位置，left 直接跳到重複字元的下一格
def longest_unique_dict(s):
    last = {}
    left = 0
    best = 0
    for right, ch in enumerate(s):
        if ch in last:
            left = max(left, last[ch] + 1)
        last[ch] = right
        best = max(best, right - left + 1)
    return best
