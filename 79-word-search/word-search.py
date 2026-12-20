from collections import Counter


class Solution(object):
    def exist(self, board, word):
        """
        :type board: List[List[str]]
        :type word: str
        :rtype: bool
        """
        m = len(board)
        n = len(board[0])

        if len(word) > m * n:
            return False

        board_counts = Counter(ch for row in board for ch in row)
        word_counts = Counter(word)
        for ch, cnt in word_counts.items():
            if board_counts[ch] < cnt:
                return False

        def dfs(r, c, idx):
            if board[r][c] != word[idx]:
                return False
            if idx == len(word) - 1:
                return True

            temp = board[r][c]
            board[r][c] = "#"

            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and board[nr][nc] != "#":
                    if dfs(nr, nc, idx + 1):
                        board[r][c] = temp
                        return True

            board[r][c] = temp
            return False

        for r in range(m):
            for c in range(n):
                if dfs(r, c, 0):
                    return True

        return False