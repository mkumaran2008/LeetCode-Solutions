class Solution(object):
    def longestSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 2:
            return n

        pref = [1] * n
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                pref[i] = pref[i - 1] + 1

        suff = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                suff[i] = suff[i + 1] + 1

        ans = max(pref)

        # Extend left/right ends by 1 via single replacement
        if n > 1:
            ans = max(ans, 1 + suff[1], pref[n - 2] + 1)

        # Try replacing nums[i] to connect left and right non-decreasing runs
        for i in range(1, n - 1):
            ans = max(ans, pref[i - 1] + 1, suff[i + 1] + 1)
            if nums[i - 1] <= nums[i + 1]:
                ans = max(ans, pref[i - 1] + 1 + suff[i + 1])

        return ans