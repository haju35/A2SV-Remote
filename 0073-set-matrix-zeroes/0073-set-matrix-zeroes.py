
class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything.
        Modify matrix in-place instead.
        """

        rows = set()
        cols = set()

        # Step 1: Find all positions containing zero
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if matrix[i][j] == 0:
                    rows.add(i)
                    cols.add(j)

        # Step 2: Set the corresponding rows and columns to zero
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if i in rows or j in cols:
                    matrix[i][j] = 0
