class Solution(object):
    def sumOfTheDigitsOfHarshadNumber(self, x):
        """
        :type x: int
        :rtype: int
        """
        dig = 0
        stor = x
        while x > 0:
            dig += x % 10
            x //= 10
        if stor % dig == 0:
            return dig
        return -1
