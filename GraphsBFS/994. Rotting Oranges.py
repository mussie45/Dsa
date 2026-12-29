from collections import deque

class Solution(object):
    def orangesRotting(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        q = deque()
        visit = set()
        res = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    if res == 0:
                        res = -1
                    q.append([i, j])
                    visit.add((i, j))

        while q:
            for _ in range(len(q)):
                r, c = q.popleft()
                neighbors = [[r + 1, c], [r, c + 1], [r - 1, c], [r, c - 1]]
                for ro, co in neighbors:
                    if ro < 0 or co < 0 or ro >= len(grid) or co >= len(grid[0]) or (ro, co) in visit or grid[ro][co] == 0:
                        continue
                    visit.add((ro, co))
                    grid[ro][co] = 2
                    q.append([ro, co])
            res += 1
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    return -1
        return res
