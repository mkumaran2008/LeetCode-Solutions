class Solution(object):
    def canJump(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        farthest = 0
        last_idx = len(nums) - 1

        for i, jump in enumerate(nums):
            if i > farthest:
                return False
            if i + jump > farthest:
                farthest = i + jump
            if farthest >= last_idx:
                return True

        return True