class Solution(object):
    def findMaxAverage(self, nums, k):
        window = sum(nums[:k])
        res = window
        for r in range(k, len(nums)):
            window += nums[r]
            window -= nums[r - k]
            res = max(res, window)
        return float(res) / k
