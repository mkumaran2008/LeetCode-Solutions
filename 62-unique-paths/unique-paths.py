class Solution(object):
    def uniquePaths(self, m, n):
        """
        :type m: int
        :type n: int
        :rtype: int
        """
        total_steps = m + n - 2
        k = min(m - 1, n - 1)
        ans = 1
        for i in range(1, k + 1):
            ans = ans * (total_steps - k + i) // i
        return ans