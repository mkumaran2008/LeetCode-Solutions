from collections import defaultdict, deque


class Solution(object):
    def ladderLength(self, beginWord, endWord, wordList):
        """
        :type beginWord: str
        :type endWord: str
        :type wordList: List[str]
        :rtype: int
        """
        word_set = set(wordList)
        if endWord not in word_set:
            return 0

        word_len = len(beginWord)
        patterns = defaultdict(list)
        for word in word_set:
            for i in range(word_len):
                patterns[word[:i] + "*" + word[i + 1:]].append(word)

        queue = deque([(beginWord, 1)])
        visited = {beginWord}

        while queue:
            word, length = queue.popleft()
            for i in range(word_len):
                pattern = word[:i] + "*" + word[i + 1:]
                for nxt in patterns[pattern]:
                    if nxt == endWord:
                        return length + 1
                    if nxt not in visited:
                        visited.add(nxt)
                        queue.append((nxt, length + 1))
                patterns[pattern] = []

        return 0