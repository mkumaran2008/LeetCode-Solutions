from collections import Counter


class Solution(object):
    def minWindow(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: str
        """
        if not s or not t or len(t) > len(s):
            return ""

        need = Counter(t)
        required = len(need)

        window = {}
        formed = 0
        left = 0
        best_len = float("inf")
        best_range = (0, 0)

        for right, ch in enumerate(s):
            window[ch] = window.get(ch, 0) + 1
            if ch in need and window[ch] == need[ch]:
                formed += 1

            while left <= right and formed == required:
                length = right - left + 1
                if length < best_len:
                    best_len = length
                    best_range = (left, right)

                left_ch = s[left]
                window[left_ch] -= 1
                if left_ch in need and window[left_ch] < need[left_ch]:
                    formed -= 1
                left += 1

        if best_len == float("inf"):
            return ""
        return s[best_range[0]:best_range[1] + 1]