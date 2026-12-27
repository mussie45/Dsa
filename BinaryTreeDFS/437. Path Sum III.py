# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def pathSum(self, root, targetSum):
        """
        :type root: Optional[TreeNode]
        :type targetSum: int
        :rtype: int
        """
        def path(root, su):
            if not root:
                return 0
            res = 0
            if su == root.val:
                res += 1
            res += path(root.right, su - root.val)
            res += path(root.left, su - root.val)
            return res
        if not root:
            return 0
        return self.pathSum(root.left, targetSum) + self.pathSum(root.right, targetSum) + path(root, targetSum)
