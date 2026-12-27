class Solution(object):
    def dailyTemperatures(self, temperatures):
        """
        :type temperatures: List[int]
        :rtype: List[int]
        """
        stack = []
        for i in range(len(temperatures) - 1, -1, -1):
            cur = 0
            while stack and stack[-1][0] <= temperatures[i]:
                stack.pop()
            temp = temperatures[i]
            if stack:
                temperatures[i] = stack[-1][1] - i
            else:
                temperatures[i] = 0
            stack.append([temp, i])
        return temperatures
