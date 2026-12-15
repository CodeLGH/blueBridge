# @Time : 2026 2026/12/8 21:29
import sys

text = sys.stdin.read().split()

n = int(text[0])
s = int(text[1])

list1 = []
idx = 2
for i in range(n):
    list1.append([int(text[idx]), int(text[idx + 1])])
    idx += 2

list1.sort(key=lambda x: x[1])

prevCount = 0
money = sum(x[0] for x in list1)
sumAll = 0
for i in range(n):
    count = list1[i][1] - prevCount

    if money > s:
        sumAll += s*count
    else:
        sumAll += money*count

    prevCount += count
    money -= list1[i][0]

print(sumAll)