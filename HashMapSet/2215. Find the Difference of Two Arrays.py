class Solution(object):
    def findDifference(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[List[int]]
        """
        set1 = set(nums1)
        set2 = set(nums2)
        res1 = []
        res2 = []
        for i in range(max(len(nums1), len(nums2))):
            if i < len(nums1) and nums1[i] not in set2:
                res1.append(nums1[i])
                set2.add(nums1[i])
            if i < len(nums2) and nums2[i] not in set1:
                res2.append(nums2[i])
                set1.add(nums2[i])
        return [res1, res2]
