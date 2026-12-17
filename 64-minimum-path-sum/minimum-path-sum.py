class Solution(object):
    def minPathSum(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        m = len(grid)
        n = len(grid[0])

        dp = [0] * n
        dp[0] = grid[0][0]

        # First row: only reachable by moving right
        for j in range(1, n):
            dp[j] = dp[j - 1] + grid[0][j]

        # Remaining rows
        for i in range(1, m):
            # First column: only reachable by moving down
            dp[0] += grid[i][0]
            for j in range(1, n):
                dp[j] = grid[i][j] + min(dp[j], dp[j - 1])

        return dp[n - 1]