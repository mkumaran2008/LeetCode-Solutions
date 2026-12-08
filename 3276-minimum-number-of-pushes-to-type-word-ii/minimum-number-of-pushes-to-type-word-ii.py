class Solution(object):
    def minimumPushes(self, word):
        """
        :type word: str
        :rtype: int
        """
        freq = [0] * 26
        for ch in word:
            freq[ord(ch) - ord('a')] += 1

        # Sort frequencies in descending order
        freq.sort(reverse=True)

        total_pushes = 0
        for i, count in enumerate(freq):
            if count == 0:
                break
            pushes_per_char = (i // 8) + 1
            total_pushes += count * pushes_per_char

        return total_pushes