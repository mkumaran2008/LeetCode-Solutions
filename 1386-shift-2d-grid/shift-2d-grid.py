class Solution(object):
    def shiftGrid(self, grid, k):
        """
        :type grid: List[List[int]]
        :type k: int
        :rtype: List[List[int]]
        """
        m = len(grid)
        n = len(grid[0])
        total = m * n
        shift = k % total

        ans = [[0] * n for _ in range(m)]
        for r in range(m):
            for c in range(n):
                new_idx = (r * n + c + shift) % total
                ans[new_idx // n][new_idx % n] = grid[r][c]

        return ans