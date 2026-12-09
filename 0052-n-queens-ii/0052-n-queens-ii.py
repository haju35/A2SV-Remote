class Solution:
    def totalNQueens(self, n: int) -> int:
        cols = set()
        diagonals1 = set()
        diagonals2 = set()

        count = 0

        def backtrack(row):
            nonlocal count

            if row == n:
                count += 1
                return

            for col in range(n):
                diagonal1 = row - col
                diagonal2 = row + col

                if (col in cols or
                    diagonal1 in diagonals1 or
                    diagonal2 in diagonals2):
                    continue

                cols.add(col)
                diagonals1.add(diagonal1)
                diagonals2.add(diagonal2)

                backtrack(row + 1)

                cols.remove(col)
                diagonals1.remove(diagonal1)
                diagonals2.remove(diagonal2)

        backtrack(0)
        return count