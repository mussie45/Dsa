# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def deleteMiddle(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        num_nod = 0
        num = head
        while num:
            num_nod += 1
            num = num.next
        dummy = ListNode(0, head)
        prev, cur = dummy, head
        mid = num_nod // 2
        while cur:
            if mid == 0:
                prev.next = cur.next
                cur = None
                break
            mid -= 1
            prev = cur
            cur = cur.next
        return dummy.next
