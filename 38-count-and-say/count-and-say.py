class Solution(object):
    def countAndSay(self, n):
        """
        :type n: int
        :rtype: str
        """
        s = "1"

        for _ in range(1, n):
            next_s = []
            i = 0
            length = len(s)

            while i < length:
                count = 1
                while i + 1 < length and s[i] == s[i + 1]:
                    i += 1
                    count += 1
                next_s.append(str(count) + s[i])
                i += 1

            s = "".join(next_s)

        return s