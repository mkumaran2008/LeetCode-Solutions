class Solution(object):
    def wordBreak(self, s, wordDict):
        """
        :type s: str
        :type wordDict: List[str]
        :rtype: List[str]
        """
        word_set = set(wordDict)
        max_len = max(len(w) for w in word_set) if word_set else 0
        memo = {}

        def dfs(start):
            if start == len(s):
                return [""]
            if start in memo:
                return memo[start]

            sentences = []
            end_limit = min(len(s), start + max_len)
            for end in range(start + 1, end_limit + 1):
                word = s[start:end]
                if word in word_set:
                    for rest in dfs(end):
                        if rest:
                            sentences.append(word + " " + rest)
                        else:
                            sentences.append(word)

            memo[start] = sentences
            return sentences

        return dfs(0)