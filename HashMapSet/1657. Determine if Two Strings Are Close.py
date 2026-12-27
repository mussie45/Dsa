class Solution(object):
    def closeStrings(self, word1, word2):
        if len(word1) != len(word2):
            return False
        has1 = {}
        has2 = {}
        for i in range(len(word1)):
            has1[word1[i]] = 1 + has1.get(word1[i], 0)
            has2[word2[i]] = 1 + has2.get(word2[i], 0)
        if set(has1.keys()) != set(has2.keys()):
            return False
        lis1 = sorted(has1.values())
        lis2 = sorted(has2.values())
        return lis1 == lis2
