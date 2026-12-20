"""10.5 後綴運算式求值【常考】

tokens 是一個後綴運算式（逆波蘭表示法：運算子寫在它的兩個數字後面），算出結果。
運算子只有 + - * /，數字可能是負的；除法要往 0 的方向捨去（6 / -4 → -1）。
運算式一定合法，也不會除以 0。（LeetCode 150）

範例：
    ["2", "1", "+", "3", "*"]   →  9   （(2 + 1) * 3）
    ["4", "13", "5", "/", "+"]  →  6   （4 + 13 / 5，13 / 5 捨去成 2）
    ["6", "-4", "/"]            →  -1
    ["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]  →  22
"""


# 解法一：stack；數字放進去，遇到運算子拿出兩個算完再放回去
def eval_rpn(tokens):
    stack = []
    for t in tokens:
        if t in ("+", "-", "*", "/"):
            b = stack.pop()
            a = stack.pop()
            if t == "+":
                stack.append(a + b)
            elif t == "-":
                stack.append(a - b)
            elif t == "*":
                stack.append(a * b)
            else:
                stack.append(int(a / b))
        else:
            stack.append(int(t))
    return stack.pop()


# 解法二：一樣用 stack，運算子用 dict 對應到要做的計算，少一串 if
def eval_rpn_dict(tokens):
    ops = {
        "+": lambda a, b: a + b,
        "-": lambda a, b: a - b,
        "*": lambda a, b: a * b,
        "/": lambda a, b: int(a / b),
    }
    stack = []
    for t in tokens:
        if t in ops:
            b = stack.pop()
            a = stack.pop()
            stack.append(ops[t](a, b))
        else:
            stack.append(int(t))
    return stack.pop()
