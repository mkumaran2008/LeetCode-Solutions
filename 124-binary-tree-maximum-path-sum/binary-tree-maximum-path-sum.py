class Solution(object):
    def maxPathSum(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        best = [float('-inf')]

        def dfs(node):
            if not node:
                return 0

            left_gain = max(dfs(node.left), 0)
            right_gain = max(dfs(node.right), 0)

            best[0] = max(best[0], node.val + left_gain + right_gain)
            return node.val + max(left_gain, right_gain)

        dfs(root)
        return best[0]