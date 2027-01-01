class Solution(object):
    def rob(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        prev2, prev1 = 0, 0
        for money in nums:
            prev2, prev1 = prev1, max(prev1, prev2 + money)
        return prev1