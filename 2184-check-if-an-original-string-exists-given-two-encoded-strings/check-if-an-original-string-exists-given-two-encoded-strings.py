class Solution(object):
    def possiblyEquals(self, s1, s2):
        m, n = len(s1), len(s2)
        memo = {}

        def dfs(i, j, diff):
            key = (i, j, diff)

            if key in memo:
                return memo[key]

            if i == m and j == n:
                return diff == 0

            # Try numbers from s1
            num = 0
            for k in range(i, min(i + 3, m)):
                if not s1[k].isdigit():
                    break
                num = num * 10 + int(s1[k])
                if dfs(k + 1, j, diff + num):
                    memo[key] = True
                    return True

            # Try numbers from s2
            num = 0
            for k in range(j, min(j + 3, n)):
                if not s2[k].isdigit():
                    break
                num = num * 10 + int(s2[k])
                if dfs(i, k + 1, diff - num):
                    memo[key] = True
                    return True

            # Match wildcard against a letter
            if diff > 0 and j < n and s2[j].isalpha():
                memo[key] = dfs(i, j + 1, diff - 1)
                return memo[key]

            if diff < 0 and i < m and s1[i].isalpha():
                memo[key] = dfs(i + 1, j, diff + 1)
                return memo[key]

            # Match literal letters
            if diff == 0 and i < m and j < n:
                if s1[i].isalpha() and s1[i] == s2[j]:
                    memo[key] = dfs(i + 1, j + 1, 0)
                    return memo[key]

            memo[key] = False
            return False

        return dfs(0, 0, 0)