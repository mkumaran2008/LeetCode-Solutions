# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def recoverTree(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: None Do not return anything, modify root in-place instead.
        """
        first = None
        second = None
        prev = None
        curr = root

        while curr:
            if curr.left:
                pred = curr.left
                while pred.right and pred.right is not curr:
                    pred = pred.right

                if not pred.right:
                    pred.right = curr
                    curr = curr.left
                    continue
                else:
                    pred.right = None

            if prev and prev.val > curr.val:
                if not first:
                    first = prev
                second = curr

            prev = curr
            curr = curr.right

        if first and second:
            first.val, second.val = second.val, first.val