class Solution(object):
    def combinationSum3(self, k, n):
        """
        :type k: int
        :type n: int
        :rtype: List[List[int]]
        """
        res = []
        def back(i, cur):
            if len(cur) == k:
                if sum(cur) == n:
                    res.append(cur[:])
                return
            for j in range(i, 10):
                cur.append(j)
                back(j + 1, cur)
                cur.pop()
        back(1, [])
        return res
