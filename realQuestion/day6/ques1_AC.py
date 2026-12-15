# @Time : 2026 2026/12/7 18:38



def getMax(list1):
    maxVal = 0
    for val in list1:
        if val >= maxVal:
            maxVal = val
    return maxVal

def getMin(list1):
    minVal = 1000
    for val in list1:
        if val <= minVal:
            minVal = val

    return minVal

# 该种数据初始化在某些平台可能引发段错误
# N = sys.stdin.read().strip()
# # 小孩个数
# n = int(N[0])
#
# # 小孩圈
# list1 = []
#
#
# for i in range(n):
#     list1.append(int(N[i + 1]))

# 这种是通用的第一行输入一个数, 第二行输入多个数的写法
# 1. 读取第一行的整数 n
n = int(input())

# 2. 读取第二行，按空格切分，并转为整数列表
list1 = list(map(int, input().split()))

# 补充个数
ans = 0

# 当最大值==最小值的时候其实就是所有值都相等
# 其实这里可以写 max(list1) != min(list1)
while getMax(list1) != getMin(list1):
    # 变化量列表, 记录每一轮交换后每个小孩对应的糖果变化量
    changeList = []

    for i in range(n):
        # 当前我自己的一半
        # 由于这里涉及的都是整数, 所以用//, 会比/精度更高, 并且计算更快
        # 而且由于这里都是偶数//2, 所以不用担心向下取整造成的误差
        # 如果存在这种误差就用Fraction
        minusHalf = list1[i] // 2
        # 上一个人的一半
        addHalf = list1[i - 1] // 2

        # 注意此处用-号连接
        changeList.append(addHalf - minusHalf)
        # 不能在循环中做运算, 因为在下轮循环的时候list1[i - 1]就会变化从而会影响下一个元素的运算
        # list1[i] += Fraction(list1[i - 1], 2)
        # list1[i] -= half



    # 此处val为临时变量!!!不能通过修改val来修改list1的值!!!
    # for idx, val in enumerate(list1):
    #     val += changeList[idx]
    #     if val % 2 != 0:
    #         val += 1
    #         ans += 1


    for i in range(n):
        list1[i] += changeList[i]

        # 该轮交换结束后检验是否是偶数
        if list1[i] % 2 != 0:
            ans += 1
            list1[i] += 1

print(ans)

