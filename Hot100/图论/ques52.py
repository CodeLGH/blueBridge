# @Time : 2026 2026/12/16 22:07

# 输入：grid = [[2,1,1],[1,1,0],[0,1,1]]
# 输出：4
from typing import List


class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        # if 1 not in grid:
        #     return 0


        directions = [(1,0),(-1,0),(0,1),(0,-1)]

        def bfs(x, y):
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
        boolean = True
        minute = 0
        while boolean:

            if flag == 0:
                for i in range(len(grid)):
                    for j in range(len(grid[0])):
                        if grid[i][j] == 2:
                            orange.append([i, j])
                            flag = 1
            else:
                orange = temp

            temp = []
            for m in range(len(orange)):
                temp.extend(bfs(orange[m][0], orange[m][1]))

            if not temp:
                boolean = False
                if any(1 in row for row in grid):
                    return -1
            else:
                minute += 1



        return minute


