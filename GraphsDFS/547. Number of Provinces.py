class Solution(object):
    def findCircleNum(self, isConnected):
        """
        :type isConnected: List[List[int]]
        :rtype: int
        """
        n = len(isConnected)
        visted = [False] * n
        province = 0
        def dfs(node):
            visted[node] = True
            for j in range(n):
                if isConnected[node][j] == 1 and not visted[j]:
                    dfs(j)
        for i in range(n):
            if not visted[i]:
                dfs(i)
                province += 1
        return province
