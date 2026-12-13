class Solution(object):
    def maxActiveSectionsAfterTrade(self, s):
        """
        :type s: str
        :rtype: int
        """
        initial_ones = s.count("1")
        # Augmented string t = '1' + s + '1'
        t = "1" + s + "1"

        # Build lengths of alternating runs starting with '1' (or group by char)
        runs = []
        count = 1
        for i in range(1, len(t)):
            if t[i] == t[i - 1]:
                count += 1
            else:
                runs.append((t[i - 1], count))
                count = 1
        runs.append((t[-1], count))

        # A '1' run at index i surrounded by '0' runs at i-1 and i+1
        # lets us merge both '0' runs into '1's for a net gain of runs[i-1][1] + runs[i+1][1]
        max_delta = 0
        for i in range(1, len(runs) - 1):
            if runs[i][0] == "1" and runs[i - 1][0] == "0" and runs[i + 1][0] == "0":
                gain = runs[i - 1][1] + runs[i + 1][1]
                if gain > max_delta:
                    max_delta = gain

        return initial_ones + max_delta