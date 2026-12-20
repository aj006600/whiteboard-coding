"""12.8 只出現一次的數字【加分】

nums 裡只有一個數字出現一次，其他每個數字都剛好出現兩次，回傳只出現一次的那個。
nums 不會是空的。（LeetCode 136）

範例：
    [2, 2, 1]        → 1
    [4, 1, 2, 1, 2]  → 4
    [1]              → 1
"""


# 最直覺：dict 數每個數字出現幾次，找次數是 1 的
def single_number_count(nums):
    counts = {}
    for x in nums:
        counts[x] = counts.get(x, 0) + 1
    for x, c in counts.items():
        if c == 1:
            return x


# 解法一：set，第一次看到放進去，第二次看到拿出來，最後剩下的就是答案
def single_number_set(nums):
    seen = set()
    for x in nums:
        if x in seen:
            seen.remove(x)
        else:
            seen.add(x)
    return seen.pop()


# 解法二：XOR，一樣的數字互相抵銷，剩下的就是答案
def single_number_xor(nums):
    result = 0
    for x in nums:
        result ^= x
    return result
