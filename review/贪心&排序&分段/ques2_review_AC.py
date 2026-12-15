# @Time : 2026 2026/12/5 23:04


# 贪心 宗旨就是先处理要求低的
def solution(people):
    # 用时3分钟
    # 定义答案数组
    answer = []

    #  因为身高矮的不会对高的造成影响, 所以高个子是要求低的, 所以把身高高的放前面,
    #  在同等身高下, 面前的人越少要求越低, 所以同等身高优先排面前人少的
    people.sort(reverse=True, key=lambda x : (x[0], -x[1]))

    for i in range(len(people)):
        # 直接插入, 刚好预留出people[i][1]个空位置
        answer.insert(people[i][1], people[i])

    return answer

print(solution([[7, 0], [4, 4], [7, 1], [5, 0], [6, 1], [5, 2]]))