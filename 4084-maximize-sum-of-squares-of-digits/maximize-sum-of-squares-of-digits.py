class Solution(object):
    def maxSumOfSquares(self, num, sum):
        """
        :type num: int
        :type sum: int
        :rtype: str
        """
        if sum > 9 * num:
            return ""

        digits = []
        for _ in range(num):
            d = min(9, sum)
            digits.append(str(d))
            sum -= d

        return "".join(digits)