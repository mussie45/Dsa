class Solution(object):
    def maxVowels(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        v = {"a", "e", "i", "o", "u"}
        x = 0
        count = 0
        for i in s[:k]:
            if i in v:
                count += 1
        for i in range(len(s) - k):
            x = max(x, count)
            if s[i + k] in v:
                count += 1
            if s[i] in v:
                count -= 1
        x = max(x, count)
        return x
