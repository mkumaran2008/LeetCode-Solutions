# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        prev = None
        curr = head

        while curr:
            nxt = curr.next   # Save next node
            curr.next = prev  # Reverse the pointer
            prev = curr       # Advance prev
            curr = nxt        # Advance curr

        return prev