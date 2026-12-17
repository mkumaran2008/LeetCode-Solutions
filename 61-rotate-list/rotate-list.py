# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution(object):
    def rotateRight(self, head, k):
        """
        :type head: Optional[ListNode]
        :type k: int
        :rtype: Optional[ListNode]
        """
        if not head or not head.next or k == 0:
            return head

        # 1. Compute length n and locate the current tail
        length = 1
        tail = head
        while tail.next:
            tail = tail.next
            length += 1

        # 2. Reduce k modulo length; no rotation needed if 0
        steps = k % length
        if steps == 0:
            return head

        # 3. Connect tail to head to form a cycle
        tail.next = head

        # 4. Advance (length - steps - 1) nodes from head to reach the new tail
        new_tail = head
        for _ in range(length - steps - 1):
            new_tail = new_tail.next

        # 5. New head is after new_tail; break the cycle
        new_head = new_tail.next
        new_tail.next = None

        return new_head