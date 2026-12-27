from collections import deque

# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def maxLevelSum(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        q = deque([root])
        res = 0
        cur = 0
        ma = float('-inf')
        while q:
            cur += 1
            curs = 0
            for _ in range(len(q)):
                node = q.popleft()
                curs += node.val
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            if curs > ma:
                ma = curs
                res = cur
        return res
