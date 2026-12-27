class Solution(object):
    def maxPoints(self, points):
        """
        :type points: List[List[int]]
        :rtype: int
        """
        n = len(points)
        if n <= 2:
            return n

        def gcd(a, b):
            while b:
                a, b = b, a % b
            return a

        ans = 1

        for i in range(n):
            x1, y1 = points[i]
            slopes = {}
            max_for_i = 0

            for j in range(i + 1, n):
                x2, y2 = points[j]
                dx = x2 - x1
                dy = y2 - y1

                if dx == 0:
                    slope = (0, 1)
                elif dy == 0:
                    slope = (1, 0)
                else:
                    if dx < 0:
                        dx, dy = -dx, -dy
                    g = gcd(abs(dx), abs(dy))
                    slope = (dx // g, dy // g)

                count = slopes.get(slope, 0) + 1
                slopes[slope] = count
                if count > max_for_i:
                    max_for_i = count

            ans = max(ans, max_for_i + 1)

        return ans