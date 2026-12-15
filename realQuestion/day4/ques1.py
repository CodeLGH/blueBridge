

def solution(people):


    # 将people列表正向排序, 按身高从大到小
    # 因为对小身高的人操作不会对大身高的人产生影响, 所以优先安排大身高, 所以从大到小

    # 在身高相同的情况下应该对面前人数进行排序, 要求高即是面前人数多的, 所以应该先处理面前人数多的

    # 在贪心算法中，不能让“要求高的人”先排，否则“要求低的人”一插队，就会把“要求高的人”的坑位搞乱
    # 面前人多的, 就是要求高的, 所以身高同等的状况下, 需要按照k进行二次排序, 让要求低的(k低的在前)
    # people.sort(reverse=True, key=lambda x: x[0])

    # reverse = True 降序  第一个元素要求大的在前, 不调整, 第二个元素要求小的在前, 加负号
    people.sort(reverse=True, key=lambda x:(x[0] , -x[1]))

    # 以下这两种写法等价
    # people.sort(reverse=False, key=lambda x : (-x[0], x[1]))
    # people.sort(reverse=True, key=lambda x:(x[0] , -x[1]))
    answer = []

    # 直接插入, 在答案数组中预留出people[i][1]个位置, 即使后来的小身高插入在那个位置都不会造成影响
    for i in range(len(people)):
        answer.insert(people[i][1], people[i])

    return answer

print(solution([[7,0], [4,4], [7,1], [5,0], [6,1], [5,2]]))
