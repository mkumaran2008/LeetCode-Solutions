# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution(object):
    def buildTree(self, inorder, postorder):
        """
        :type inorder: List[int]
        :type postorder: List[int]
        :rtype: Optional[TreeNode]
        """
        inorder_index = {val: i for i, val in enumerate(inorder)}
        self.postorder_idx = len(postorder) - 1

        def helper(left, right):
            if left > right:
                return None

            root_val = postorder[self.postorder_idx]
            self.postorder_idx -= 1

            root = TreeNode(root_val)
            mid = inorder_index[root_val]

            root.right = helper(mid + 1, right)
            root.left = helper(left, mid - 1)
            return root

        return helper(0, len(inorder) - 1)