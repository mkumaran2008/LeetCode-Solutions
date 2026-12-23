class Solution(object):
    def appealSum(self, s):
        """
        :type s: str
        :rtype: int
        """
        last = {}
        cur = 0
        total = 0

        for i, ch in enumerate(s):
            prev = last.get(ch, -1)
            cur += i - prev
            total += cur
            last[ch] = i

        return total