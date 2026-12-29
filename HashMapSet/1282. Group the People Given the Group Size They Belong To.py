class Solution(object):
    def groupThePeople(self, groupSizes):
        """
        :type groupSizes: List[int]
        :rtype: List[List[int]]
        """
        has = {}
        res = []
        for i in range(len(groupSizes)):
            if groupSizes[i] not in has:
                has[groupSizes[i]] = [[i], 1]
            else:
                has[groupSizes[i]][0].append(i)
                has[groupSizes[i]][1] += 1
            if groupSizes[i] == has[groupSizes[i]][1]:
                res.append(has[groupSizes[i]][0])
                del has[groupSizes[i]]
        return res
