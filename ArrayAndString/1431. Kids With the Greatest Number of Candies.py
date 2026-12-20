class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        """
        :type candies: List[int]
        :type extraCandies: int
        :rtype: List[bool]
        """
        maxca = max(candies)
        res = [True] * len(candies)
        for i in range(len(candies)):
            if candies[i] + extraCandies < maxca:
                res[i] = False
        return res