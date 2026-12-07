class Solution(object):
    def minimumChanges(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        n = len(s)
        INF = 10**9

        # Precompute divisors d (1 <= d < L) for each possible substring length L
        divisors = [[] for _ in range(n + 1)]
        for length in range(2, n + 1):
            for d in range(1, length):
                if length % d == 0:
                    divisors[length].append(d)

        # cost[l][r] = min changes to make s[l..r] semi-palindromic
        cost = [[INF] * n for _ in range(n)]
        for l in range(n):
            for r in range(l + 1, n):
                length = r - l + 1
                best = INF
                for d in divisors[length]:
                    changes = 0
                    for offset in range(d):
                        # Collect indices l + offset, l + offset + d, ... up to r
                        indices = list(range(l + offset, r + 1, d))
                        left, right = 0, len(indices) - 1
                        while left < right:
                            if s[indices[left]] != s[indices[right]]:
                                changes += 1
                            left += 1
                            right -= 1
                    if changes < best:
                        best = changes
                cost[l][r] = best

        # dp[i][j] = min changes to split s[0..i-1] into j semi-palindromes
        dp = [[INF] * (k + 1) for _ in range(n + 1)]
        dp[0][0] = 0

        for j in range(1, k + 1):
            for i in range(2 * j, n + 1):
                for prev in range(2 * (j - 1), i - 1):
                    if dp[prev][j - 1] + cost[prev][i - 1] < dp[i][j]:
                        dp[i][j] = dp[prev][j - 1] + cost[prev][i - 1]

        return dp[n][k]