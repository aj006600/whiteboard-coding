"""2.8 數字三角形【必考】

印出 n 行：第 i 行印出 1 到 i 的數字，中間不空格。

範例：n = 4
1
12
123
1234

假設 1 <= n <= 9（兩位數會讓形狀歪掉）；n = 0 時什麼都不印。
"""


# 解法一：巢狀迴圈，一次印一個數字
def number_triangle_loop(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(j, end="")
        print()


# 解法二：一層迴圈，每行是上一行再接一個數字
def number_triangle_accumulate(n):
    row = ""
    for i in range(1, n + 1):
        row += str(i)
        print(row)
