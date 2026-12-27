class Solution(object):
    def maxArea(self, height):
        mx = 0
        left = 0
        right = len(height)-1
        while left < right:
            h = min(height[left],height[right])
            wid = right - left
            if h *wid >= mx:
                mx = h * wid
            nex = max(height[left],height[right])
            if nex == height[left]:
                right -= 1
            else:
                left += 1

        return mx
