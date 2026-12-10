class Solution(object):
    def findKthSmallest(self, coins, k):
        """
        :type coins: List[int]
        :type k: int
        :rtype: int
        """
        n = len(coins)
        max_ans = min(coins) * k
        subsets = []  # list of (lcm_val, sign)

        def gcd(a, b):
            while b:
                a, b = b, a % b
            return a

        def lcm(a, b):
            return a * b // gcd(a, b)

        for mask in range(1, 1 << n):
            cur_lcm = 1
            bits = 0
            valid = True

            for i in range(n):
                if (mask >> i) & 1:
                    bits += 1
                    cur_lcm = lcm(cur_lcm, coins[i])
                    if cur_lcm > max_ans:
                        valid = False
                        break

            if valid:
                sign = 1 if (bits % 2 == 1) else -1
                subsets.append((cur_lcm, sign))

        def count_le(x):
            total = 0
            for cur_lcm, sign in subsets:
                total += sign * (x // cur_lcm)
            return total

        low, high = 1, max_ans
        while low < high:
            mid = (low + high) // 2
            if count_le(mid) >= k:
                high = mid
            else:
                low = mid + 1

        return low