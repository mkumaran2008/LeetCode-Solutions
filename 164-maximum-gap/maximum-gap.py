class Solution(object):
    def maximumGap(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n < 2:
            return 0

        min_val, max_val = min(nums), max(nums)
        if min_val == max_val:
            return 0

        bucket_size = max(1, (max_val - min_val) // (n - 1))
        bucket_count = (max_val - min_val) // bucket_size + 1

        # Each bucket stores [min_in_bucket, max_in_bucket]
        buckets = [[float("inf"), float("-inf")] for _ in range(bucket_count)]

        for num in nums:
            idx = (num - min_val) // bucket_size
            if num < buckets[idx][0]:
                buckets[idx][0] = num
            if num > buckets[idx][1]:
                buckets[idx][1] = num

        max_gap = 0
        prev_max = min_val

        for b_min, b_max in buckets:
            if b_min > b_max:
                continue  # Empty bucket
            gap = b_min - prev_max
            if gap > max_gap:
                max_gap = gap
            prev_max = b_max

        return max_gap