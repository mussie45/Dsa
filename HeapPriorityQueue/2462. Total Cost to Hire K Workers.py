class Solution(object):
    def totalCost(self, costs, k, candidates):
        """
        :type costs: List[int]
        :type k: int
        :type candidates: int
        :rtype: int
        """
        res = []
        left = costs[:candidates]
        right = costs[max(candidates, len(costs) - candidates):]

        heapq.heapify(right)
        heapq.heapify(left)

        l = candidates
        r = len(costs) - candidates - 1

        for _ in range(k):
            leftmin = left[0] if left else float("inf")
            rightmin = right[0] if right else float("inf")

            if leftmin > rightmin:
                res.append(heapq.heappop(right))
                if l <= r:
                    heapq.heappush(right, costs[r])
                    r -= 1
            else:
                res.append(heapq.heappop(left))
                if l <= r:
                    heapq.heappush(left, costs[l])
                    l += 1

        return sum(res)
