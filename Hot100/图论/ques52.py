# @Time : 2026 2026/12/16 22:07

# 输入：grid = [[2,1,1],[1,1,0],[0,1,1]]
# 输出：4
from typing import List


class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        # if 1 not in grid:
        #     return 0

        # 偏移量数组
        directions = [(1,0),(-1,0),(0,1),(0,-1)]


        # 单次bfs, 非多次
        def bfs(x, y):
            # 记录新腐烂的橘子
            badOrange = []

            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]) and grid[nx][ny] == 1:
                    grid[nx][ny] = 2
                    badOrange.append([nx, ny])

            return badOrange

        flag = 0
        temp = []
        orange = []
        minute = 0
        while True:

            # 第一次循环时候由于没有badOrange返回, 就遍历寻找源头
            if flag == 0:
                for i in range(len(grid)):
                    for j in range(len(grid[0])):
                        if grid[i][j] == 2:
                            orange.append([i, j])
                            flag = 1
            else:
                orange = temp



            temp = []
            # 根据上一轮返回的新的腐烂的橘子, 进行新一轮bfs
            for m in range(len(orange)):
                temp.extend(bfs(orange[m][0], orange[m][1]))

            # 如果已经没有新腐烂的橘子了, 说明已经感染完所有的新鲜橘子或者周围是空的, 无法感染远处的新鲜橘子
            if not temp:
                # 如果场上还有新鲜橘子, 但是已经没有感染的媒介了, 永远不可能被感染, 返回-1
                if any(1 in row for row in grid):
                    return -1
                # 执行该break说明新鲜橘子都感染结束
                break
            else:
                # 还有新的被感染的橘子, 进行下一轮, 分钟加1
                minute += 1



        return minute


