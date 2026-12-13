from bisect import bisect_right
from collections import Counter


class Solution(object):
    def gcdValues(self, nums, queries):
        """
        :type nums: List[int]
        :type queries: List[int]
        :rtype: List[int]
        """
        mx = max(nums)
        freq = Counter(nums)
        exact_gcd = [0] * (mx + 1)

        for g in range(mx, 0, -1):
            mult_count = 0
            for mult in range(g, mx + 1, g):
                mult_count += freq[mult]
            pairs = mult_count * (mult_count - 1) // 2
            # Subtract pairs whose exact GCD is a strict multiple of g
            for mult in range(2 * g, mx + 1, g):
                pairs -= exact_gcd[mult]
            exact_gcd[g] = pairs

        pref = [0] * (mx + 1)
        running = 0
        for g in range(mx + 1):
            running += exact_gcd[g]
            pref[g] = running

        return [bisect_right(pref, q) for q in queries]