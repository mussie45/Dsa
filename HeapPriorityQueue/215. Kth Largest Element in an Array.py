import heapq

class Solution(object):
    def findKthLargest(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        minheap = []
        for i in nums:
            if len(minheap) < k:
                heapq.heappush(minheap, i)
            else:
                heapq.heappushpop(minheap, i)
        return minheap[0]
