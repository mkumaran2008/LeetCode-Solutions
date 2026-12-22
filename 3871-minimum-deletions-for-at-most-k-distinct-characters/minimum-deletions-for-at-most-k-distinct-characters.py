class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        distinct_count = len(freq)
        if distinct_count <= k:
            return 0

        counts = sorted(freq.values())
        deletions_needed = distinct_count - k
        return sum(counts[:deletions_needed])