class Solution(object):
    def permuteUnique(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        nums.sort()
        n = len(nums)
        used = [False] * n
        path = []
        res = []

        def backtrack():
            if len(path) == n:
                res.append(list(path))
                return

            for i in range(n):
                if used[i]:
                    continue
                # Skip duplicate elements at the same recursion level
                if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                    continue

                used[i] = True
                path.append(nums[i])
                backtrack()
                path.pop()
                used[i] = False

        backtrack()
        return res