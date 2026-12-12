class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        m1 = 0  # Largest absolute value
        m2 = 0  # Second largest absolute value

        for x in nums:
            ax = abs(x)
            if ax >= m1:
                m2 = m1
                m1 = ax
            elif ax > m2:
                m2 = ax

        return m1 * m2 * 100000