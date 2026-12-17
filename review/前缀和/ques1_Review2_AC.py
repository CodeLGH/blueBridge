# @Time : 2026 2026/12/17 23:16
import sys

n = int(input())
superList = list(map(int, input().split()))
m = int(input())

text = sys.stdin.read().split()
subList = []
idx = 0

for i in range(m):
    subList.append([int(text[idx]), int(text[idx+1])])
    idx += 2

prevSum = [0] * (n + 1)

for idx, val in enumerate(superList):
    prevSum[idx + 1] = prevSum[idx] + val

for i in range(len(subList)):
    print(prevSum[subList[i][1]] - prevSum[subList[i][0] - 1])
