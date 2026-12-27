# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def goodNodes(self, root):
        """
        :type root: TreeNode
        :rtype: int
        """
        self.res = 0
        def dfs(root, cur):
            if not root:
                return
            if root.val >= cur:
                self.res += 1
            cur = max(cur, root.val)
            dfs(root.right, cur)
            dfs(root.left, cur)
        dfs(root, float('-inf'))
        return self.res
