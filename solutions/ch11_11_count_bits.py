"""11.11 數 1 的個數（位元運算）【加分】

1. hamming_weight(n)：n >= 0，回傳 n 的二進位裡有幾個 1。（LeetCode 191）
2. count_bits(n)：回傳長度 n + 1 的 list，第 i 格是 i 的二進位裡有幾個 1。（LeetCode 338）

範例：
    hamming_weight(11) → 3（11 的二進位是 1011）
    hamming_weight(0) → 0
    count_bits(5) → [0, 1, 1, 2, 1, 2]
"""


# 用內建：bin() 轉成 "0b1011" 這樣的字串，再數有幾個 "1"
def hamming_weight_bin(n):
    return bin(n).count("1")


# 解法：n & (n - 1) 會消掉最低的那個 1，消幾次就有幾個 1
def hamming_weight(n):
    count = 0
    while n:
        n &= n - 1
        count += 1
    return count


# count_bits，最直覺：0 到 n 每個數各算一次
def count_bits_each(n):
    return [hamming_weight(i) for i in range(n + 1)]


# count_bits，解法：i 的 1 的個數 = (i >> 1) 的個數 + i 的最低位
def count_bits(n):
    bits = [0] * (n + 1)
    for i in range(1, n + 1):
        bits[i] = bits[i >> 1] + (i & 1)
    return bits
