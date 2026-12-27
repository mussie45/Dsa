class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if len(nums) == 1:
            return nums[0]
        for i in range(len(nums)):
            x = nums.pop(i)
            if x in nums:
                nums.insert(i, x)
                continue
            return x
