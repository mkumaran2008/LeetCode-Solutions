class Solution(object):
    def largestRectangleArea(self, heights):
        """
        :type heights: List[int]
        :rtype: int
        """
        stack = []  # stores indices with increasing heights
        max_area = 0
        n = len(heights)

        for i in range(n + 1):
            curr_height = heights[i] if i < n else 0

            while stack and heights[stack[-1]] > curr_height:
                mid = stack.pop()
                h = heights[mid]
                left = stack[-1] if stack else -1
                width = i - left - 1
                area = h * width
                if area > max_area:
                    max_area = area

            stack.append(i)

        return max_area