class Solution(object):
    def canMakeSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        n, m = len(s), len(t)
        if n > m:
            return False

        # pref[k]: earliest index in t where s[:k] finishes matching (-1 if impossible)
        # Note: pref[0] = -1 means empty prefix s[:0] finishes right before index 0
        pref = [-1] * (n + 1)
        pref[0] = -1
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            pref[i + 1] = j
            j += 1

        # Zero replacements needed if full s matched
        if pref[n] != -1:
            return True

        # suff[i]: latest start index in t from which s[i:] can match (m if impossible)
        # Note: suff[n] = m means empty suffix s[n:] starts right after index m-1
        suff = [m] * (n + 1)
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suff[i] = j
            j -= 1

        # Try replacing s[i] (for i in 0..n-1)
        for i in range(n):
            # Prefix before i is s[:i], ending at pref[i] (valid if i == 0 or pref[i] != -1)
            if i > 0 and pref[i] == -1:
                continue
            left_end = pref[i]  # -1 if i == 0

            # Suffix after i is s[i+1:], starting at suff[i+1] (valid if i == n-1 or suff[i+1] != m)
            if i < n - 1 and suff[i + 1] == m:
                continue
            right_start = suff[i + 1]  # m if i == n - 1

            # Need at least one index in t strictly between left_end and right_start
            if left_end + 1 < right_start:
                return True

        return False