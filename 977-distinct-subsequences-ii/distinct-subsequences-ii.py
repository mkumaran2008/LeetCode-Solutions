class Solution(object):
    def distinctSubseqII(self, s):
        """
        :type s: str
        :rtype: int
        """
        MOD = 10**9 + 7
        total = 0
        last = [0] * 26

        for ch in s:
            idx = ord(ch) - ord('a')
            new_count = (total + 1) % MOD
            total = (total + new_count - last[idx]) % MOD
            last[idx] = new_count

        return total