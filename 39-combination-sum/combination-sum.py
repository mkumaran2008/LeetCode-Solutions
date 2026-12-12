class Solution(object):
    def combinationSum(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        result = []
        path = []
        n = len(candidates)

        def backtrack(start, remaining):
            if remaining == 0:
                result.append(list(path))
                return
            if remaining < 0 or start == n:
                return

            for i in range(start, n):
                val = candidates[i]
                path.append(val)
                # Pass `i` (not `i + 1`) because the same candidate may be reused
                backtrack(i, remaining - val)
                path.pop()

        backtrack(0, target)
        return result