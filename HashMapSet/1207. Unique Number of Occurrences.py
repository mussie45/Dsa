class Solution(object):
    def uniqueOccurrences(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """
        has = {}
        for i in arr:
            has[i] = 1 + has.get(i, 0)
        occ = set()
        for k, v in has.items():
            if v in occ:
                return False
            occ.add(v)
        return True
