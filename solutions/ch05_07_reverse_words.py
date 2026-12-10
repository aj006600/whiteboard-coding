"""5.7 反轉句子裡的單字順序【常考】

把句子裡的單字順序反過來（單字本身不反轉）。
單字之間可能有好幾個空白，前後也可能有空白；
回傳的句子單字之間只留一個空白，前後不留空白。

範例：
    s = "the sky is blue" → "blue is sky the"
    s = "  hello world  " → "world hello"
    s = "a good   example" → "example good a"
    s = "" → ""
"""


# 用內建：split() 切出單字，反轉後用一個空白接回去
def reverse_words_builtin(s):
    return " ".join(s.split()[::-1])


# 解法一：不用 split，自己掃字元切出單字，再從最後一個單字往前放
def reverse_words_manual(s):
    words = []
    word = ""
    for ch in s:
        if ch == " ":
            if word != "":
                words.append(word)
            word = ""
        else:
            word += ch
    if word != "":
        words.append(word)
    result = []
    for i in range(len(words) - 1, -1, -1):
        result.append(words[i])
    return " ".join(result)
