class Solution(object):
    def fractionToDecimal(self, numerator, denominator):
        """
        :type numerator: int
        :type denominator: int
        :rtype: str
        """
        if numerator == 0:
            return "0"

        result = []

        # Determine sign before taking absolute values
        if (numerator < 0) ^ (denominator < 0):
            result.append("-")

        num = abs(numerator)
        den = abs(denominator)

        integer_part, remainder = divmod(num, den)
        result.append(str(integer_part))

        if remainder == 0:
            return "".join(result)

        result.append(".")
        seen = {}  # remainder -> index in result where its digit starts

        while remainder != 0:
            if remainder in seen:
                idx = seen[remainder]
                result.insert(idx, "(")
                result.append(")")
                break

            seen[remainder] = len(result)
            remainder *= 10
            digit, remainder = divmod(remainder, den)
            result.append(str(digit))

        return "".join(result)