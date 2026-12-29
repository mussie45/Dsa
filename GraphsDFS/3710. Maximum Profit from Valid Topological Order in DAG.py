class Solution(object):
    def maxProfit(self, n, edges, score):
        """
        :type n: int
        :type edges: List[List[int]]
        :type score: List[int]
        :rtype: int
        """
        pre = [0] * n

        for u, v in edges:
            pre[v] |= (1 << u)

        memo = [-1] * (1 << n)

        def dfs(mask, pos):
            if pos > n:
                return 0

            if memo[mask] != -1:
                return memo[mask]

            res = 0

            for i in range(n):
                if mask & (1 << i):
                    continue

                if (mask & pre[i]) == pre[i]:
                    profit = score[i] * pos
                    res = max(res, profit + dfs(mask | (1 << i), pos + 1))

            memo[mask] = res
            return res

        return dfs(0, 1)
