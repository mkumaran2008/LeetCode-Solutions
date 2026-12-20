class Solution(object):
    def setZeroes(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: None Do not return anything, modify matrix in-place instead.
        """
        m = len(matrix)
        n = len(matrix[0])
        first_col_zero = False

        # Step 1: Check if column 0 has any zeros
        for i in range(m):
            if matrix[i][0] == 0:
                first_col_zero = True
                break

        # Step 2: Use row 0 and col 0 as markers for remaining columns
        for i in range(m):
            for j in range(1, n):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0

        # Step 3: Zero out interior cells based on markers
        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0

        # Step 4: Zero out first row if marked
        if matrix[0][0] == 0:
            for j in range(n):
                matrix[0][j] = 0

        # Step 5: Zero out first column if it originally had a zero
        if first_col_zero:
            for i in range(m):
                matrix[i][0] = 0