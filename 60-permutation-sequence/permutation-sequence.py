import math


class Solution(object):
    def getPermutation(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: str
        """
        numbers = [str(i) for i in range(1, n + 1)]
        k -= 1
        result = []

        for remaining in range(n, 0, -1):
            block_size = math.factorial(remaining - 1)
            index = k // block_size
            result.append(numbers.pop(index))
            k %= block_size

        return "".join(result)