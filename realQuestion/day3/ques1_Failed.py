# 该文件运行结果正确, 但是在洛谷上超出了时间


from fractions import Fraction

def getMax(list1):
    max = list1[0][1]
    for i in list1:
        if i[1] > max:
            max = i[1]
    return max

# 士兵总量
# 总体训练
n, s = map(int, input().split())

# 士兵集合 [训练金额, 次数]
list1 = []
for i in range(n):
    a, b = map(int, input().split())
    list1.append([a, b])

# 总体训练的次数
s_num = 0
# 分开训练总共的价钱
sum = 0
# 判断训练结束的标识 False为结束
while getMax(list1) > 0:

    price_sum = 0 # 本次单独训练所需要的价钱
    minus = 0 # 本次训练人数

    for i in list1:
        if i[1] > 0:
            price_sum += i[0]
            minus += 1
            i[1] -= 1

    if Fraction(price_sum, minus) >= Fraction(s, minus):
        s_num += 1
        continue

    if Fraction(price_sum, minus) < Fraction(s, minus):
        sum += price_sum


sum += s_num*s

print(sum)
