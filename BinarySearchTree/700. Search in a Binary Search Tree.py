# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def searchBST(self, root, val):
        """
        :type root: Optional[TreeNode]
        :type val: int
        :rtype: Optional[TreeNode]
        """
        self.res = None
        def dfs(root):
            if not root:
                return
            if root.val == val:
                self.res = root
                return
            elif root.val > val:
                dfs(root.left)
            else:
                dfs(root.right)
        dfs(root)
        return self.res
