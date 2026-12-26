class Solution(object):
    def minCut(self, s):
        """
        :type s: str
        :rtype: int
        """
        n = len(s)
        # cuts[i] = min cuts needed for prefix s[:i+1]
        cuts = list(range(n))

        for center in range(n):
            # Odd-length palindromes centered at center
            l, r = center, center
            while l >= 0 and r < n and s[l] == s[r]:
                cuts[r] = 0 if l == 0 else min(cuts[r], cuts[l - 1] + 1)
                l -= 1
                r += 1

            # Even-length palindromes centered between center and center + 1
            l, r = center, center + 1
            while l >= 0 and r < n and s[l] == s[r]:
                cuts[r] = 0 if l == 0 else min(cuts[r], cuts[l - 1] + 1)
                l -= 1
                r += 1

        return cuts[n - 1]