# @Time : 2026 2026/12/8 20:44
import sys

n = int(input())

# 给定数组
superList = list(map(int, input().split()))

m = int(input())

text = sys.stdin.read().split()

# 把给定的m个区间统一在一个数组里
subList = []
idx = 0
for i in range(m):
    subList.append([int(text[idx]), int(text[idx+1])])
    idx += 2

# preSum[n] = 开头到第n个元素的和
# preSum[1] = superList[0]
# 这里把长度初始化为n + 1是为了防止上一个前缀和为空指针 preSum[i - 1], 而且也不会导致索引混乱
preSum = [0] * (n + 1)

# 由于preSum从第一位才开始有意义, 所以直接从1开始循环, 循环n次
for i in range(1, n + 1):
    # 当前点的前缀和 = 上一个点的前缀和 + 这两个前缀和相差的点
    preSum[i] = preSum[i - 1] + superList[i - 1]

ans = []

for j in range(m):
    # append(终点前缀和 - 起点前缀和)
    # !!!!!!!!!!!!!!!!!!!!!
    # preSum[n] 是第n个元素及以前的元素, 即包括n本身
    # 所以这里写preSum[subList[j][1]] - preSum[subList[j][0] - 1]
    # 因为如果起点处不-1, 是包括起点的, 会把起点也剪掉
    # 相当于添加的是[起点+1, 终点]这一段的元素之和
    # 所以要-1
    ans.append((preSum[subList[j][1]] - preSum[subList[j][0] - 1]))

for val in ans:
    print(val)