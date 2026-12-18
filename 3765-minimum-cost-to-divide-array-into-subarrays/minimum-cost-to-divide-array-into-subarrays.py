class Solution(object):
    def minimumCost(self, nums, cost, k):
        """
        :type nums: List[int]
        :type cost: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)

        pref_nums = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]

        suff_cost = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suff_cost[i] = suff_cost[i + 1] + cost[i]

        dp = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            best = float("inf")
            for j in range(i, n):
                cur_cost = suff_cost[i] - suff_cost[j + 1]
                val = (
                    (pref_nums[j + 1] + k) * cur_cost
                    + k * suff_cost[j + 1]
                    + dp[j + 1]
                )
                if val < best:
                    best = val
            dp[i] = best

        return dp[0]