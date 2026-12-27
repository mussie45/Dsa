class Solution(object):
    def longestSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        l = 0
        res = 0
        count = 0
        for r in range(len(nums)):
            while nums[r] == 0 and count == 1:
                if nums[l] == 0:
                    count -= 1
                l += 1
            if nums[r] == 0:
                count += 1
            res = max(res, r - l)
        return res
