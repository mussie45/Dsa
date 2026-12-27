class Solution(object):
    def asteroidCollision(self, asteroids):
        """
        :type asteroids: List[int]
        :rtype: List[int]
        """
        nw = []
        for i in asteroids:
            if i < 0:
                nw.append(-1)
            else:
                nw.append(1)
        stack = []
        for i in range(len(asteroids) - 1, -1, -1):
            cur = True
            while stack and stack[-1][1] == -1 and nw[i] == 1:
                if abs(stack[-1][0]) > abs(asteroids[i]):
                    cur = False
                    break
                elif abs(stack[-1][0]) < abs(asteroids[i]):
                    stack.pop()
                else:
                    stack.pop()
                    cur = False
                    break
            if cur:
                stack.append([asteroids[i], nw[i]])
        res = []
        for i in range(len(stack) - 1, -1, -1):
            res.append(stack[i][0])
        return res
