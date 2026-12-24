class Solution(object):
    def connect(self, root):
        """
        :type root: Node
        :rtype: Node
        """
        if not root:
            return None

        leftmost = root

        while leftmost.left:
            head = leftmost
            while head:
                # 1. Connect children of the same parent
                head.left.next = head.right

                # 2. Bridge across adjacent parents using head.next
                if head.next:
                    head.right.next = head.next.left

                head = head.next

            leftmost = leftmost.left

        return root