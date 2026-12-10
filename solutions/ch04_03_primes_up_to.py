"""4.3 列出 n 以內的質數【常考】

回傳 2 到 n（含 n）之間所有的質數，由小到大。

範例：
    n = 10 → [2, 3, 5, 7]
    n = 2 → [2]
    n = 1 → []
"""


# 輔助函式：判斷一個數是不是質數（同 4.2 解法二）
def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


# 解法一：每個數字都判斷一次
def primes_basic(n):
    result = []
    for k in range(2, n + 1):
        if is_prime(k):
            result.append(k)
    return result


# 解法二：篩法，找到一個質數就把它的倍數全部劃掉
def primes_sieve(n):
    prime = [True] * (n + 1)
    result = []
    for i in range(2, n + 1):
        if prime[i]:
            result.append(i)
            for j in range(i * i, n + 1, i):
                prime[j] = False
    return result
