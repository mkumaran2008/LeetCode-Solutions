from collections import Counter


class Solution(object):
    def findSubstring(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: List[int]
        """
        if not s or not words:
            return []

        word_len = len(words[0])
        num_words = len(words)
        total_len = word_len * num_words
        n = len(s)

        if n < total_len:
            return []

        target_count = Counter(words)
        result = []

        for offset in range(word_len):
            left = offset
            right = offset
            seen_count = Counter()
            matched = 0

            while right + word_len <= n:
                word = s[right:right + word_len]
                right += word_len

                if word in target_count:
                    seen_count[word] += 1
                    matched += 1

                    while seen_count[word] > target_count[word]:
                        left_word = s[left:left + word_len]
                        seen_count[left_word] -= 1
                        matched -= 1
                        left += word_len

                    if matched == num_words:
                        result.append(left)
                        left_word = s[left:left + word_len]
                        seen_count[left_word] -= 1
                        matched -= 1
                        left += word_len
                else:
                    seen_count.clear()
                    matched = 0
                    left = right

        return result