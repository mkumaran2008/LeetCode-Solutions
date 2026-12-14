class Solution(object):
    def countPyramids(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        m, n = len(grid), len(grid[0])
        total = 0

        # 1. Regular pyramids: apex at (r, c), expanding downward (bottom-up traversal)
        pyr = [row[:] for row in grid]
        for r in range(m - 2, -1, -1):
            for c in range(n):
                if pyr[r][c] == 1:
                    left = pyr[r + 1][c - 1] if c - 1 >= 0 else 0
                    mid = pyr[r + 1][c]
                    right = pyr[r + 1][c + 1] if c + 1 < n else 0
                    pyr[r][c] = 1 + min(left, mid, right)
                    total += pyr[r][c] - 1

        # 2. Inverse pyramids: apex at (r, c), expanding upward (top-down traversal)
        inv = [row[:] for row in grid]
        for r in range(1, m):
            for c in range(n):
                if inv[r][c] == 1:
                    left = inv[r - 1][c - 1] if c - 1 >= 0 else 0
                    mid = inv[r - 1][c]
                    right = inv[r - 1][c + 1] if c + 1 < n else 0
                    inv[r][c] = 1 + min(left, mid, right)
                    total += inv[r][c] - 1

        return total