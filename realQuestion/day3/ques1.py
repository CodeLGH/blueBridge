# ANS Clear

# from Deepseek
import sys
# 使用这种方式读取比input快
inputs = sys.stdin.read().split()


n = int(inputs[0])
s = int(inputs[1])

list1 = []
idx = 2
for _ in range(n):
    p = int(inputs[idx])
    c = int(inputs[idx + 1])
    list1.append([p, c])
    idx += 2

# 获取一批个人所花费的钱
personal = sum(i[0] for i in list1)

# 已经进行的次数
prev_count = 0

# 总金额
sum = 0

# 将list1按照次数从小到大排序
list1.sort(reverse=False, key=lambda x: x[1])

for i in range(n):
    # 本段执行的次数 = 当前(即所需最低次数的)士兵的次数 - 已经进行的次数
    count = list1[i][1] - prev_count


    # 贪心比较
    if personal >= s:
        sum += s * count
    else:
        sum += count * personal

    # 进行完这一批, 该士兵的次数已经用完, 后续不计算其个人花费, 总花费 -= 该士兵个人花费
    personal -= list1[i][0]
    # 这一批进行的次数算入已经进行的次数, 防止下一批重复计算
    prev_count += count

print(sum)