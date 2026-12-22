class Solution(object):
    def restoreIpAddresses(self, s):
        """
        :type s: str
        :rtype: List[str]
        """
        n = len(s)
        if n < 4 or n > 12:
            return []

        result = []
        path = []

        def backtrack(start):
            remaining = n - start
            parts_left = 4 - len(path)

            # Prune if remaining digits cannot form the needed octets
            if remaining < parts_left or remaining > parts_left * 3:
                return

            if len(path) == 4:
                if start == n:
                    result.append(".".join(path))
                return

            for length in range(1, 4):
                if start + length > n:
                    break
                segment = s[start:start + length]

                # Reject leading zeros for multi-digit segments
                if length > 1 and segment[0] == "0":
                    break

                if int(segment) <= 255:
                    path.append(segment)
                    backtrack(start + length)
                    path.pop()

        backtrack(0)
        return result