# Wrong Answer

# 分段贪心&排序
total = 0 # 总价
# 士兵数量&团购费用
n,s = map(int, input().split())

# 士兵集合 [价格, 次数]
def getNewIndex(list1, oldIndex):
    for index in range(oldIndex, len(list1)):
        if list1[index][1] > 0:
            return index
    return -1


list1 = []
for i in range(n):
    a, b = map(int, input().split())
    list1.append([a, b])

# 表示按照第二个元素对列表进行升序排序
list1.sort(reverse=False, key=lambda a: a[1])


index = 0
while index < len(list1):

    # 以最小次数为段, 在最小次数变为0之前, 单次总价不会改变
    index = getNewIndex(list1, index)
    if index == -1:
        break
    cur = 0 # 本批分次费用
    count = list1[index][1] # 本段的执行次数
    for i in range(index, len(list1)):
        cur += list1[i][0]
        list1[i][1] -= count

    if s >= cur:
        total += s*count
    elif s < cur:
        total += cur * count

print(total)








