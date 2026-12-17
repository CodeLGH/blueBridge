# @Time : 2026 2026/12/17 18:48
from collections import deque
from typing import List


def orangesRotting(self, grid: List[List[int]]) -> int:

    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    q = deque()
    fresh = 0
    minute = 0
    for i in range (len(grid)):
        for j in range (len(grid[0])):
            if grid[i][j] == 1:
                fresh += 1
            if grid[i][j] == 2:
                q.append((i, j))


    if fresh == 0:
        return 0

    while q and fresh > 0:
        for i in range (len(q)):
            x, y = q.popleft()

            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]) and grid[nx][ny] == 1:
                    grid[nx][ny] = 2
                    q.append((nx, ny))
                    fresh -= 1
        minute += 1

    if fresh == 0:
        return minute

    return -1