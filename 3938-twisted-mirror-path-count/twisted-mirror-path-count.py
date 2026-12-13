class Solution(object):
    def uniquePaths(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        MOD = 10**9 + 7
        m = len(grid)
        n = len(grid[0])

        # memo[(i, j, d)] -> (x, y) final landing cell or None if out of bounds
        # d = 0: moving right (0, +1), d = 1: moving down (+1, 0)
        memo = {}

        def resolve(i, j, d):
            state = (i, j, d)
            if state in memo:
                return memo[state]

            if d == 0:
                ni, nj = i, j + 1
            else:
                ni, nj = i + 1, j

            if ni >= m or nj >= n:
                memo[state] = None
                return None

            if grid[ni][nj] == 0:
                memo[state] = (ni, nj)
                return (ni, nj)

            # grid[ni][nj] == 1 (mirror): reflect before entering (ni, nj)
            # Moving right into mirror -> turns down (d=1), steps from (ni, nj)
            # Moving down into mirror -> turns right (d=0), steps from (ni, nj)
            next_d = 1 if d == 0 else 0
            res = resolve(ni, nj, next_d)
            memo[state] = res
            return res

        dp = [[0] * n for _ in range(m)]
        dp[0][0] = 1

        for i in range(m):
            for j in range(n):
                ways = dp[i][j]
                if ways == 0:
                    continue
                for d in (0, 1):
                    target = resolve(i, j, d)
                    if target is not None:
                        ti, tj = target
                        dp[ti][tj] = (dp[ti][tj] + ways) % MOD

        return dp[m - 1][n - 1] % MOD