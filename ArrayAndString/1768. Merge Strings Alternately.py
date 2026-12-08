class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        altr = True
        res = ""
        w1 = w2 = 0
        while w1 < len(word1) and w2 < len(word2):
            if altr:
                res += word1[w1]
                altr = False
                w1 += 1
            else:
                res += word2[w2]
                altr = True
                w2 += 1
        if w1 < len(word1):
            res += word1[w1: ]
        elif w2 < len(word2):
            res += word2[w2: ]
            
        return res