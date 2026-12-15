# @Time : 2026 2026/12/11 18:21
import sys
n = int(input())
superList = list(map(int, input().split()))

m = int(input())
text = sys.stdin.read().split()
subList = []
idx = 0

for i in range(m):
    subList.append([int(text[idx]), int(text[idx + 1])])
    idx += 2

prevAdd = [0] * (n + 1)

for idx, val in enumerate(superList):
    prevAdd[idx + 1] = prevAdd[idx] + val

ans = []

for i in range(m):
    num = prevAdd[subList[i][1]] - prevAdd[subList[i][0] - 1]
    ans.append(num)

for val in ans:
    print(val)