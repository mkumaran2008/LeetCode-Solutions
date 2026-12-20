class Solution(object):
    def combine(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: List[List[int]]
        """
        result = []
        path = []

        def backtrack(start):
            if len(path) == k:
                result.append(list(path))
                return

            needed = k - len(path)
            limit = n - needed + 1

            for i in range(start, limit + 1):
                path.append(i)
                backtrack(i + 1)
                path.pop()

        backtrack(1)
        return result