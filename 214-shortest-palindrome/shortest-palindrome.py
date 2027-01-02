class Solution(object):
    def shortestPalindrome(self, s):
        """
        :type s: str
        :rtype: str
        """
        if not s:
            return ""

        rev = s[::-1]
        combined = s + "#" + rev
        lps = [0] * len(combined)

        # Build LPS (longest proper prefix which is also suffix) array
        length = 0
        for i in range(1, len(combined)):
            while length > 0 and combined[i] != combined[length]:
                length = lps[length - 1]
            if combined[i] == combined[length]:
                length += 1
            lps[i] = length

        longest_prefix_pal_len = lps[-1]
        suffix_to_prepend = rev[: len(s) - longest_prefix_pal_len]
        return suffix_to_prepend + s