from collections import defaultdict, deque

class Solution(object):
    def findMinHeightTrees(self, n, edges):
        """
        :type n: int
        :type edges: List[List[int]]
        :rtype: List[int]
        """
        if n == 1:
            return [0]
        adj = defaultdict(list)
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        edges_cnt = {}
        leaves = deque()
        for src, nei in adj.items():
            if len(nei) == 1:
                leaves.append(src)
            edges_cnt[src] = len(nei)
        while leaves:
            if n <= 2:
                return list(leaves)
            for _ in range(len(leaves)):
                node = leaves.popleft()
                n -= 1
                for nei in adj[node]:
                    edges_cnt[nei] -= 1
                    if edges_cnt[nei] == 1:
                        leaves.append(nei)
