"""3.2 判斷質數【常考】

判斷整數 n 是不是質數（只能被 1 和自己整除、而且大於 1 的整數）。

範例：
    n = 7 → True
    n = 9 → False
    n = 2 → True
    n = 1 → False（1 不是質數）
    n = 0、負數 → False

變化題（同一個檔案）：
    primes_sieve：回傳 2 到 n 之間所有的質數，由小到大
"""


# 解法一：從 2 試到 n - 1
def is_prime_basic(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True


# 解法二：只試到根號 n（i * i <= n）
def is_prime_sqrt(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


# 變化題：列出 n 以內的質數，篩法：找到一個質數就把它的倍數全部劃掉
def primes_sieve(n):
    prime = [True] * (n + 1)
    result = []
    for i in range(2, n + 1):
        if prime[i]:
            result.append(i)
            for j in range(i * i, n + 1, i):
                prime[j] = False
    return result
