# Wrong Answer


# [高度, 前面大于等于身高的人数]

def getNextMin(people):
    min = set()

    for p in people:
        a = p[0]
        min.add(a)
    return min


def solution(people):

    # 答案数组
    answer = []
    for i in range(len(people)):
        answer.append([0, 0])
    # 按照高度升序排序
    people.sort(reverse=False, key = lambda x:x[0])
    # 获取身高从小到大的集合
    minH = getNextMin(people)

    # 确定最矮人的位置
    length = len(people)
    min_index = 0
    while min_index < len(minH):
        element = list(minH)[min_index]
        min_index += 1
        # 大于等于当前身高的人数
        count = 0
        for i in people:
            if i[0] >= element:
                count += 1

        index = 0
        for i in range(index, length):
            if people[i][0] != element:
                continue
        # ---------------------------------------------
        # 思路每轮是在answer里面预留people[i][1]个空位, 然后紧跟着最后一个空位填充, 填充之后不算为空位
            # if p[0] == element:
            #     answer[p[1]] = p
            #     length -= 1
            times = 0
            for ans in answer:
                if ans[0] == 0:
                    times += 1
                if times == people[i][1]:
                    ans = people[i]





    # index = []
    # for i in range(len(people)):
    #     if people[0][0] == people[i][0]:
    #         answer[people[i][1]] = people[i]
    #         index.append(i)
    #
    # for I in index:
    #     del people[i]


    # 统计小于等于第二矮的人的数目




    return answer

print(solution([[4,0],[4,3],[4,1],[4,2]])) # AC


