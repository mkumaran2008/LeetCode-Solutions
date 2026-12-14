class Solution(object):
    def maxNumOfSubstrings(self, s):
        """
        :type s: str
        :rtype: List[str]
        """
        first = {}
        last = {}
        for i, ch in enumerate(s):
            if ch not in first:
                first[ch] = i
            last[ch] = i

        intervals = []
        for ch, start in first.items():
            end = last[ch]
            k = start
            valid = True
            while k <= end:
                cur_first = first[s[k]]
                if cur_first < start:
                    valid = False
                    break
                end = max(end, last[s[k]])
                k += 1
            if valid:
                intervals.append((start, end))

        intervals.sort(key=lambda x: x[1])

        result = []
        prev_end = -1
        for start, end in intervals:
            if start > prev_end:
                result.append(s[start:end + 1])
                prev_end = end

        return result