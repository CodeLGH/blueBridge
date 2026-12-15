# 分段&贪心&排序
import sys

# 使用这种读法比input()要快
inputs = sys.stdin.read().split()

n = int(inputs[0]) # 士兵数量
s = int(inputs[1]) # 团购费用

# [金额, 次数]
list1 = []
idx = 2
for i in range(n):
    for _ in range(n):
        p = int(inputs[idx])
        c = int(inputs[idx + 1])
        list1.append([p, c])
        idx += 2

# 根据次数由小到大排序
list1.sort(reverse=False, key=lambda a: a[1])

# 最小次数的元素的索引
sum = 0
index = 0



def getANS(index, s):
    count = list1[index][1]
    sum_individual = 0
    for i in range(index, len(list1)):
        sum_individual += list1[i][0]
        list1[i][1] -= count
    if index == len(list1):
        sum += list1[index][0]*count
        return sum
    if sum_individual >= s:
        sum += s * count
    else:
        sum += (sum_individual * count)

    index += 1
    getANS(index, s)


print(getANS(0, s))