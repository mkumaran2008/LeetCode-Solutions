# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution(object):
    def sortedListToBST(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[TreeNode]
        """
        n = 0
        ptr = head
        while ptr:
            n += 1
            ptr = ptr.next

        self.curr = head

        def build(left, right):
            if left > right:
                return None

            mid = (left + right) // 2
            left_tree = build(left, mid - 1)

            root = TreeNode(self.curr.val)
            self.curr = self.curr.next

            right_tree = build(mid + 1, right)

            root.left = left_tree
            root.right = right_tree
            return root

        return build(0, n - 1)