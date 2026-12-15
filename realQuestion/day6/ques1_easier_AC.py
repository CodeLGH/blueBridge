# @Time : 2026 2026/12/7 19:40

# 结合deepseek指导, 有以下几种精简的写法

def solution1():
    # 自己的思路-changeList
    n = int(input())
    list1 = list(map(int, input().split()))
    ans = 0
    while max(list1) != min(list1):

        changeList = []

        for i in range(n):
             addHalf = list1[i - 1] // 2
             minusHalf = list1[i] // 2
             changeList.append(addHalf - minusHalf)

        for i in range(n):
            list1[i] += changeList[i]
            if list1[i] % 2 != 0:
                list1[i] += 1
                ans += 1

    print(ans)

# 这种方法没有用changeList, 空间复杂度比较小
def solution2():
    n = int(input())
    list1 = list(map(int, input().split()))
    ans = 0

    # 上一个人的一半

    while max(list1) != min(list1):
        prev_half = list1[-1] // 2
        for i in range(n):

            # 当前自己的一半
            curr_half = list1[i] // 2
            list1[i] = curr_half + prev_half

            if list1[i] % 2 != 0:
                list1[i] += 1
                ans += 1

            # 轮到下一个人的时候, 上一个人的一半就是现在的人的一半
            prev_half = curr_half
    print(ans)