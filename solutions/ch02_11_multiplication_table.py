"""2.11 九九乘法表【必考】

印出下三角形的乘法表：第 i 行印出 1×i 到 i×i，項目之間用一個空格隔開。
n 預設是 9，可以傳小一點的 n 方便練習。

範例：n = 4
1x1=1
1x2=2 2x2=4
1x3=3 2x3=6 3x3=9
1x4=4 2x4=8 3x4=12 4x4=16

行尾不要有多餘的空格。
"""


# 解法一：巢狀迴圈，用 end 控制空格和換行
def multiplication_table_loop(n=9):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            if j < i:
                print(f"{j}x{i}={j * i}", end=" ")
            else:
                print(f"{j}x{i}={j * i}")


# 解法二：每行先組成 list，再用 join 接起來
def multiplication_table_join(n=9):
    for i in range(1, n + 1):
        row = []
        for j in range(1, i + 1):
            row.append(f"{j}x{i}={j * i}")
        print(" ".join(row))
