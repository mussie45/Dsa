class Solution(object):
    def equalPairs(self, grid):
        n = len(grid)
        rows = {}
        for row in grid:
            key = tuple(row)
            rows[key] = rows.get(key, 0) + 1
        res = 0
        for j in range(n):
            col = tuple(grid[i][j] for i in range(n))
            res += rows.get(col, 0)
        return res
