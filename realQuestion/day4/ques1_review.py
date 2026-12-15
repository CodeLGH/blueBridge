# @Time : 2026 2026/12/5 22:58

def solution(people):

    answer = []
    people.sort(reverse=True, key=lambda x : (x[0], -x[1]))

    for i in range(len(people)):
        answer.insert(people[i][1], people[i])

    return answer

print(solution([[7,0], [4,4], [7,1], [5,0], [6,1], [5,2]]))