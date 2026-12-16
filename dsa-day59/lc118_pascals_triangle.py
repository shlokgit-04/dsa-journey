# LC 118 Pascal's Triangle (easy, DP)
# https://leetcode.com/problems/pascals-triangle/
# Submission 2217786259 - Accepted 30/30 (Dec 15, 2026)


class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        rows = []
        for i in range(numRows):
            rows.append([1] * (i + 1))
            for j in range(1, i):
                rows[i][j] = rows[i - 1][j - 1] + rows[i - 1][j]
        return rows
