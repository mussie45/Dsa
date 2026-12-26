class Solution(object):
    def findMinArrowShots(self, points):
        """
        :type points: List[List[int]]
        :rtype: int
        """
        points.sort(key=lambda x: x[1])
        arrows = len(points)
        finish = float("-inf")

        for start, end in points:
            if start > finish:
                finish = end
            else:
                arrows -= 1
        return arrows
