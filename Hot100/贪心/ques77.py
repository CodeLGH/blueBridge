# @Time : 2026 2026/12/8 22:29
# 给定一个数组 prices
# 它的第 i 个元素 prices[i] 表示一支给定股票第 i 天的价格。
#
# 你只能选择某一天买入这只股票
# 并选择在未来的某一个不同的日子卖出该股票
# 设计一个算法来计算你所能获取的最大利润。
#
# 返回你可以从这笔交易中获取的最大利润。如果你不能获取任何利润，返回 0 。
import sys


# 输入：[7,1,5,3,6,4]
# 输出：5
# 在第 2 天（股票价格 = 1）的时候买入
# 第 5 天（股票价格 = 6）的时候卖出，最大利润 = 6-1 = 5 。
# 注意利润不能是 7-1 = 6, 因为卖出价格需要大于买入价格；同时，你不能在买入前卖出股票。



# 暴力 TLE
def solution(prices):
    ans = []
    for i in range(len(prices)):
        if max(prices[i:]) - prices[i] > 0:
            ans.append(max(prices[i:]) - prices[i])

    if len(ans) == 0:
        return 0

    return max(ans)

def solution2(prices):
    # 思路:假设今天卖出, 往前推在哪一天购买利润最大
    # 出现过的历史最低价

    # float('inf') 浮点型的无穷大
    # sys.maxsize 整形无穷大
    min_price = prices[0]
    max_profit = 0
    for idx, val in enumerate(prices):
        if min_price > val:
            min_price = val
        if max_profit < val - min_price:
            max_profit = val - min_price

    return max_profit

