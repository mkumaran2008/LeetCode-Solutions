# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def insertionSortList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        if not head or not head.next:
            return head

        dummy = ListNode(0, head)
        last_sorted = head
        curr = head.next

        while curr:
            if curr.val >= last_sorted.val:
                last_sorted = curr
            else:
                prev = dummy
                while prev.next.val < curr.val:
                    prev = prev.next

                # Detach curr and insert after prev
                last_sorted.next = curr.next
                curr.next = prev.next
                prev.next = curr

            curr = last_sorted.next

        return dummy.next