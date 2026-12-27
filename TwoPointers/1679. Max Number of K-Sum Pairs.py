class Solution(object):
    def maxOperations(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        stor = {}
        res = 0
        for i in nums:
            if k - i in stor:
                res += 1
                stor[k - i] -= 1
                if stor[k - i] == 0:
                    del stor[k - i]
                continue
            stor[i] = 1 + stor.get(i, 0)

        return res
