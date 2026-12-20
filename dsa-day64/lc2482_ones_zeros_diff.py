class Solution:
    def onesMinusZeros(self, grid: list[list[int]]) -> list[list[int]]:
        m, n = len(grid), len(grid[0])
        rows = [2 * sum(row) - n for row in grid]
        cols = [2 * sum(col) - m for col in zip(*grid)]
        return [[rows[i] + cols[j] for j in range(n)] for i in range(m)]
