class Solution(object):
    def pivotIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        left = 0
        right = sum(nums[1:len(nums)])
        for r in range(len(nums) - 1):
            if left == right:
                return r
            left += nums[r]
            right -= nums[r + 1]
        if left == right:
            return len(nums) - 1
        return -1
