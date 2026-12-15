class Solution(object):
    def isMatch(self, s, p):
        """
        :type s: str
        :type p: str
        :rtype: bool
        """
        m, n = len(s), len(p)
        dp = [False] * (n + 1)
        dp[0] = True

        # Empty string s can only match leading '*' characters in p
        for j in range(1, n + 1):
            if p[j - 1] == '*':
                dp[j] = dp[j - 1]

        for i in range(1, m + 1):
            prev_diag = dp[0]
            dp[0] = False

            for j in range(1, n + 1):
                temp = dp[j]
                if p[j - 1] == '*':
                    # dp[j] -> '*' matches 0 chars; dp[j - 1] -> '*' matches 1+ chars
                    dp[j] = dp[j] or dp[j - 1]
                elif p[j - 1] == '?' or s[i - 1] == p[j - 1]:
                    dp[j] = prev_diag
                else:
                    dp[j] = False
                prev_diag = temp

        return dp[n]