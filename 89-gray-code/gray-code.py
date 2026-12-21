class Solution(object):
    def grayCode(self, n):
        """
        :type n: int
        :rtype: List[int]
        """
        total = 1 << n
        return [i ^ (i >> 1) for i in range(total)]