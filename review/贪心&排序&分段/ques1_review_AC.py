# @Time : 2026 2026/12/3 21:44
import sys


# 读取数据
inputs = sys.stdin.read().split()

n = int(inputs[0])
s = int(inputs[1])

idx = 2
# [金额, 次数]
soldiers = []
for i in range(n):
    # a = int(inputs[idx])
    # b = int(inputs[idx + 1])
    soldiers.append([int(inputs[idx]), int(inputs[idx + 1])])
    idx += 2

# 按照次数从小到大排序, 即升序排序
soldiers.sort(reverse=False, key=lambda x: x[1])

# 获取服役士兵单独一次的费用
personal = sum(x[0] for x in soldiers)

# 已经进行过的次数
previous_count = 0

# 总金额
price = 0
for i in range(n):
    # 本批应该进行的次数
    count = soldiers[i][1] - previous_count

    if s > personal:
        price += personal*count
    else:
        price += s*count

    previous_count += count

    personal -= soldiers[i][0]

print(price)