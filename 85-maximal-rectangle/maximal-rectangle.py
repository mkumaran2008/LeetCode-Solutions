class Solution(object):
    def maximalRectangle(self, matrix):
        """
        :type matrix: List[List[str]]
        :rtype: int
        """
        if not matrix or not matrix[0]:
            return 0

        cols = len(matrix[0])
        heights = [0] * cols
        max_area = 0

        for row in matrix:
            for c in range(cols):
                if row[c] == "1":
                    heights[c] += 1
                else:
                    heights[c] = 0

            # Largest Rectangle in Histogram using a monotonic stack
            stack = []
            for i in range(cols + 1):
                curr_h = heights[i] if i < cols else 0
                while stack and heights[stack[-1]] > curr_h:
                    h = heights[stack.pop()]
                    w = i if not stack else i - stack[-1] - 1
                    area = h * w
                    if area > max_area:
                        max_area = area
                stack.append(i)

        return max_area