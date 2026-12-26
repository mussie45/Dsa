class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        res = [1] * len(nums)
        winl = 1
        for i in range(1, len(nums)):
            winl *= nums[i - 1]
            res[i] = winl
        winr = 1
        for i in range(len(nums) - 2, -1, -1):
            winr *= nums[i + 1]
            res[i] *= winr
        return res
