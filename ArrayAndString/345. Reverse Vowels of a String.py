class Solution(object):
    def reverseVowels(self, s):
        """
        :type s: str
        :rtype: str
        """
        l, r = 0, len(s) - 1
        res = list(s)
        lookup = {"a", "e", "i", "o", "u", "A", "E", "I", "O", "U"}
        while l < r:
            if res[l] in lookup and res[r] in lookup:
                res[l], res[r] = res[r], res[l]
                l += 1
                r -= 1
            elif res[l] in lookup and res[r] not in lookup:
                r -= 1
            elif res[r] in lookup and res[l] not in lookup:
                l += 1
            else:
                l += 1
                r -= 1
        return "".join(res)