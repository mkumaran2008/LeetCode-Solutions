class Solution(object):
    def waysToBuildRooms(self, prevRoom):
        """
        :type prevRoom: List[int]
        :rtype: int
        """
        MOD = 10**9 + 7
        n = len(prevRoom)

        tree = [[] for _ in range(n)]
        for room in range(1, n):
            tree[prevRoom[room]].append(room)

        # Precompute factorials and modular inverses up to n
        fact = [1] * (n + 1)
        for i in range(1, n + 1):
            fact[i] = fact[i - 1] * i % MOD

        inv_fact = [1] * (n + 1)
        inv_fact[n] = pow(fact[n], MOD - 2, MOD)
        for i in range(n, 0, -1):
            inv_fact[i - 1] = inv_fact[i] * i % MOD

        subtree = [1] * n

        # Compute subtree sizes iteratively (post-order) to avoid recursion limit issues
        order = []
        stack = [0]
        while stack:
            node = stack.pop()
            order.append(node)
            for child in tree[node]:
                stack.append(child)

        for node in reversed(order):
            total = 1
            for child in tree[node]:
                total += subtree[child]
            subtree[node] = total

        dp = [1] * n
        for node in reversed(order):
            if not tree[node]:
                dp[node] = 1
                continue

            # (subtree[node] - 1)! * prod(dp[child] * inv_fact[subtree[child]])
            ways = fact[subtree[node] - 1]
            for child in tree[node]:
                ways = ways * dp[child] % MOD
                ways = ways * inv_fact[subtree[child]] % MOD
            dp[node] = ways

        return dp[0]