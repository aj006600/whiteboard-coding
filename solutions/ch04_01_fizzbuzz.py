"""4.1 FizzBuzz【常考】

回傳 1 到 n 的字串 list：3 的倍數換成 "Fizz"，5 的倍數換成 "Buzz"，
同時是 3 和 5 的倍數換成 "FizzBuzz"，其他的放數字本身（轉成字串）。

範例：
    n = 5 → ["1", "2", "Fizz", "4", "Buzz"]
    n = 15 → 最後一個是 "FizzBuzz"
    n = 0 → []
"""


# 解法一：if / elif，15 的倍數要最先判斷
def fizzbuzz_if(n):
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result


# 解法二：把字串接起來，規則變多也不用排順序
def fizzbuzz_concat(n):
    result = []
    for i in range(1, n + 1):
        word = ""
        if i % 3 == 0:
            word += "Fizz"
        if i % 5 == 0:
            word += "Buzz"
        if word == "":
            word = str(i)
        result.append(word)
    return result
