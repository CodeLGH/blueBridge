# @Time : 2026 2026/12/16 20:35

# 读取同一行的两个整数
n, m = map(int, input().split())


# 如下两种数据读取法是等价的, grid法的内存和时间都会略少一点, garden法会略多一点但直观
# grid = [list(input().strip()) for _ in range(n)]

# 读取多行的数据
garden = []
for i in range(n):
    list1 = list(input().strip())
    garden.append(list1)

month = int(input())

# 偏移量
directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

# bfs(第x行, 第y列)
def bfs(x, y):

    # g用于存贮过会长出的新草
    g = []
    # f标记法, 在后面会用到for两层嵌套来把f变回g, 会导致超时
    # garden[x][y] = 'f'
    for dx, dy in directions:
         nx, ny = x + dx, y + dy
         if 0 <= nx < n and 0 <= ny < m and garden[nx][ny] == '.':
            # 把所及之处都变为草
            garden[nx][ny] = 'g'
            # 把新草坐标加入新草序列
            g.append([nx, ny])

    # 返回新草序列
    return g

# 有几个月就循环几次
for i in range(month):

    # 在第一次循环由于没有调用过bfs, 需要通过遍历来获取新草
    if i == 0:
        grass = []
        for k in range(n):
            for j in range(m):
               if garden[k][j] == 'g':
                   grass.append([k, j])
    else:
        grass = g

    # 此处的g用于存储返回的新草, 作为下一轮的bfs起点, 进行过一次的旧草无论进行多少次结果不变, 不重复考虑
    g = []
    for k in range(len(grass)):
        # g.extend()就是把返回值的列表全部依次补充到g后面
        g.extend(bfs(grass[k][0], grass[k][1]))


# 标准输出
for row in garden:
    print(''.join(row))
