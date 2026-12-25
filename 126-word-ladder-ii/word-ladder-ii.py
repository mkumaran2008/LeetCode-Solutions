from collections import defaultdict, deque


class Solution(object):
    def findLadders(self, beginWord, endWord, wordList):
        """
        :type beginWord: str
        :type endWord: str
        :type wordList: List[str]
        :rtype: List[List[str]]
        """
        word_set = set(wordList)
        if endWord not in word_set:
            return []

        word_len = len(beginWord)
        patterns = defaultdict(list)
        for word in word_set:
            for i in range(word_len):
                patterns[word[:i] + "*" + word[i + 1:]].append(word)

        parents = defaultdict(list)
        queue = deque([beginWord])
        visited = {beginWord}
        found = False

        while queue and not found:
            level_visited = set()
            for _ in range(len(queue)):
                word = queue.popleft()
                for i in range(word_len):
                    pattern = word[:i] + "*" + word[i + 1:]
                    for nxt in patterns[pattern]:
                        if nxt == endWord:
                            found = True
                        if nxt not in visited:
                            if nxt not in level_visited:
                                level_visited.add(nxt)
                                queue.append(nxt)
                            parents[nxt].append(word)
            visited |= level_visited

        if not found:
            return []

        results = []
        path = [endWord]

        def backtrack(word):
            if word == beginWord:
                results.append(path[::-1])
                return
            for parent in parents[word]:
                path.append(parent)
                backtrack(parent)
                path.pop()

        backtrack(endWord)
        return results