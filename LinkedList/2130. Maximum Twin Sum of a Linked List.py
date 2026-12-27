# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def pairSum(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: int
        """
        node = []
        while head:
            node.append(head.val)
            head = head.next
        l, r = 0, len(node) - 1
        res = 0
        while l < r:
            res = max(node[l] + node[r], res)
            l += 1
            r -= 1
        return res
