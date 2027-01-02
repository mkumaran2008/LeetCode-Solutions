class Solution(object):
    def minSubArrayLen(self, target, nums):
        """
        :type target: int
        :type nums: List[int]
        :rtype: int
        """
        left = 0
        current_sum = 0
        min_len = float("inf")

        for right, val in enumerate(nums):
            current_sum += val

            while current_sum >= target:
                window_len = right - left + 1
                if window_len < min_len:
                    min_len = window_len
                current_sum -= nums[left]
                left += 1

        return 0 if min_len == float("inf") else min_len