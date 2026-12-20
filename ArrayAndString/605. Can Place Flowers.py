class Solution(object):
    def canPlaceFlowers(self, flowerbed, n):
        """
        :type flowerbed: List[int]
        :type n: int
        :rtype: bool
        """
        pos = 0
        if len(flowerbed) == 1:
            if flowerbed[0] == 1:
                pass
            else: 
                pos += 1
            return pos >= n


        for i in range(len(flowerbed)):
            if i == 0:
                if flowerbed[i] == 1:
                    pass
                elif flowerbed[i + 1] == 0:
                    pos += 1
                    flowerbed[i] = 1
            elif i == len(flowerbed) - 1:
                if flowerbed[i] == 1:
                    pass
                elif flowerbed[i - 1] == 0:
                    pos += 1
                    flowerbed[i] = 1
            else:
                if flowerbed[i] == 1:
                    pass
                elif flowerbed[i + 1] == 0 and flowerbed[i - 1] == 0:
                    pos += 1
                    flowerbed[i] = 1
        return pos >= n
        