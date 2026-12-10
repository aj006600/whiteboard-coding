"""8.3 用堆疊解括號配對【常考】

字串 s 只包含 ()[]{} 這六種字元，判斷括號是不是正確配對：
每個左括號都要被同種類的右括號關起來，而且後開的要先關。

範例：
    "()" → True
    "()[]{}" → True
    "([]{})" → True
    "([)]" → False（順序交錯）
    "(]" → False
    "" → True
"""


# 解法一（直覺，只能處理圓括號）：計數器，左括號 +1、右括號 -1
def is_valid_counter(s):
    count = 0
    for ch in s:
        if ch == "(":
            count += 1
        elif ch == ")":
            count -= 1
            if count < 0:
                return False
    return count == 0


# 解法二：堆疊，遇到右括號就檢查最上面的左括號是不是同一種
def is_valid_stack(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack
