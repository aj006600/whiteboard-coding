"""10.2 最長不重複子字串【常考】

給一個字串 s，回傳「沒有重複字元的連續子字串」最長有多長。（LeetCode 3）

範例：
    "abcabcbb"  →  3（"abc"）
    "bbbbb"     →  1（"b"）
    "pwwkew"    →  3（"wke"；"pwke" 不連續，不算）
    ""          →  0

講義：10-sliding-window.md
自我檢查：python3 scripts/check.py ch10_02
"""


def longest_unique_brute(s):
    """最直覺：從每個起點往右延伸，遇到重複就停"""


def longest_unique_set(s):
    """解法一：滑動視窗 + set，右邊的字元重複了，就從左邊一直移出，直到不重複"""


def longest_unique_dict(s):
    """解法二：dict 記每個字元最後出現的位置，left 直接跳到重複字元的下一格"""
