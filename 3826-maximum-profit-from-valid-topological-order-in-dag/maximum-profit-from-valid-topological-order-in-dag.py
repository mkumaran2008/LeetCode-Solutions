class Solution(object):
    def maxProfit(self, n, edges, score):
        """
        :type n: int
        :type edges: List[List[int]]
        :type score: List[int]
        :rtype: int
        """
        prereq_mask = [0] * n
        for u, v in edges:
            prereq_mask[v] |= 1 << u

        size = 1 << n
        dp = [-1] * size
        dp[0] = 0

        popcount = [0] * size
        for mask in range(1, size):
            popcount[mask] = popcount[mask >> 1] + (mask & 1)

        for mask in range(size):
            cur = dp[mask]
            if cur < 0:
                continue

            pos = popcount[mask] + 1
            for node in range(n):
                bit = 1 << node
                if not (mask & bit) and (mask & prereq_mask[node]) == prereq_mask[node]:
                    nxt = mask | bit
                    cand = cur + score[node] * pos
                    if cand > dp[nxt]:
                        dp[nxt] = cand

        return dp[size - 1]