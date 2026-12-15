# @Time : 2026 2026/12/8 17:47

# 暴力解法, 会TLE
import sys

n = int(input())

list1 = list(map(int, input().split()))

m = int(input())

idx = 0
inputs = sys.stdin.read().split()
list2 = []

for i in range(m):
    list2.append([int(inputs[idx]), int(inputs[idx + 1])])
    idx += 2

ans = []
for i in range(m):
    add = 0
    for j in range(list2[i][0] - 1, list2[i][1]):
        add += list1[j]

    ans.append(add)

for val in ans:
    print(val)
