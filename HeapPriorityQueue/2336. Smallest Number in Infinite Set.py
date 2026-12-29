class SmallestInfiniteSet(object):

    def __init__(self):
        self.heap = [i for i in range(1, 10**5)]
        heapq.heapify(self.heap)

    def popSmallest(self):
        """
        :rtype: int
        """
        return heapq.heappop(self.heap)

    def addBack(self, num):
        """
        :type num: int
        :rtype: None
        """
        if not num in self.heap:
            heapq.heappush(self.heap, num)
        return num
