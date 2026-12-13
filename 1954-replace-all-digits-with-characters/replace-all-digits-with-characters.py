class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        result = list(s)
        for i in range(1, len(result), 2):
            result[i] = chr(ord(result[i - 1]) + int(result[i]))
        return "".join(result)