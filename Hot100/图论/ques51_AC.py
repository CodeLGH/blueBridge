# @Time : 2026 2026/12/14 13:04
# 给你一个由
# '1'（陆地）和
# '0'（水）组成的的二维网格，请你计算网格中岛屿的数量。
#
# 岛屿总是被水包围，并且每座岛屿只能由水平方向和 / 或竖直方向上相邻的陆地连接形成。
#
# 此外，你可以假设该网格的四条边均被水包围。
from collections import deque


# 输入：grid = [
#     ['1', '1', '1', '1', '0'],
#     ['1', '1', '0', '1', '0'],
#     ['1', '1', '0', '0', '0'],
#     ['0', '0', '0', '0', '0']
# ]


def solution(grid):

    directions = [(1,0),(-1,0),(0,1),(0,-1)]
    count = 0
    def bfs(i, j):
        q = deque()
        q.append([i, j])
        grid[i][j] = '0'
        while q:
            x, y = q.popleft()

            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if nx >= 0 and nx < len(grid) and ny >= 0 and ny < len(grid[0]) and grid[nx][ny] == '1':
                    q.append([nx, ny])
                    grid[nx][ny] = '0'

        return 1


    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == '1':
                count += bfs(i, j)


    return count

print(solution(
    [['1', '1', '1', '1', '0'],
     ['1', '1', '0', '1', '0'],
     ['1', '1', '0', '0', '0'],
     ['0', '0', '0', '0', '0']]))