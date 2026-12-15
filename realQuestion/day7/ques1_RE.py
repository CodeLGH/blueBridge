# @Time : 2026 2026/12/8 18:29
import sys

# max(list) 在比较二维列表的时候会比较列表的首位, 首位相同再比较次位
# 因为end > start 所以初始化数据时应该subList = [end, start]

# 确定列表长度
n = int(input())

# 确定总列表
superList = list(map(int, input().split()))

m = int(input())

inputs = sys.stdin.read().split()

subList = []
idx = 0
for i in range(m):
    subList.append([int(inputs[idx], int(inputs[idx+1]))])
    idx += 2

# 初始化前缀和数组
pre = [0] * (n + 1)

for i in range(1, n + 1):
    pre[i] = pre[i - 1] + superList[i]

ans = []

for j in range(m):
    ans.append(pre[subList[j][1]] - pre[subList[j][0] - 1])

for idx, val in enumerate(ans):
    if idx == 0:
        continue
    print(val)








