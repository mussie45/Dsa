class Solution(object):
    def successfulPairs(self, spells, potions, success):
        """
        :type spells: List[int]
        :type potions: List[int]
        :type success: int
        :rtype: List[int]
        """
        res = []
        potions.sort()
        for i in spells:
            cur = len(potions)
            l, r = 0, len(potions) - 1
            while l <= r:
                mid = l + ((r - l) // 2)
                if potions[mid] * i >= success:
                    cur = min(mid, cur)
                    r = mid - 1
                else:
                    l = mid + 1
            res.append(len(potions) - cur)
        return res
