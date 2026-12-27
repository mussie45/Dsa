from collections import deque

class Solution(object):
    def nearestExit(self, maze, entrance):
        """
        :type maze: List[List[str]]
        :type entrance: List[int]
        :rtype: int
        """
        row = len(maze)
        col = len(maze[0])
        queue = deque([(entrance[0], entrance[1], 0)])
        maze[entrance[0]][entrance[1]] = "*"
        while queue:
            r, c, cur = queue.popleft()
            if cur != 0 and (r == 0 or r == row - 1 or c == 0 or c == col - 1):
                return cur
            neighbors = [(r + 1, c), (r, c + 1), (r, c - 1), (r - 1, c)]
            for nr, nc in neighbors:
                if 0 <= nr < row and 0 <= nc < col:
                    if maze[nr][nc] == ".":
                        maze[nr][nc] = "*"
                        queue.append((nr, nc, cur + 1))
        return -1
