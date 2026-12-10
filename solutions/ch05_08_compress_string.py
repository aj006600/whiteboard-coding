"""5.8 字串壓縮【加分】

把連續重複的字元寫成「字元 + 連續的個數」。

範例：
    s = "aaabb" → "a3b2"
    s = "aabcccccaaa" → "a2b1c5a3"
    s = "abc" → "a1b1c1"
    s = "a" → "a1"
    s = "" → ""
"""


# 解法一：跟目前這一段的字元比，換字元時把上一段接上去
def compress_concat(s):
    if s == "":
        return ""
    result = ""
    current = s[0]
    count = 1
    for ch in s[1:]:
        if ch == current:
            count += 1
        else:
            result += current + str(count)
            current = ch
            count = 1
    result += current + str(count)
    return result


# 解法二：i 指著一段的開頭，j 往右找到這段的結尾；每段放進 list，最後 join
def compress_list(s):
    parts = []
    i = 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        parts.append(s[i] + str(j - i))
        i = j
    return "".join(parts)
