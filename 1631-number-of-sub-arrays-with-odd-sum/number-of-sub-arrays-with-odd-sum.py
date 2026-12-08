class Solution(object):
    def numOfSubarrays(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        MOD = 10**9 + 7
        even_count = 1   # Prefix sum 0 is even
        odd_count = 0
        odd_prefix = False
        ans = 0

        for x in arr:
            if x % 2 == 1:
                odd_prefix = not odd_prefix

            if odd_prefix:
                ans = (ans + even_count) % MOD
                odd_count += 1
            else:
                ans = (ans + odd_count) % MOD
                even_count += 1

        return ans