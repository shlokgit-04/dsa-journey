# LC 119 Pascal's Triangle II (easy, DP, O(k) space)
# https://leetcode.com/problems/pascals-triangle-ii/
# Submission 2217788241 - Accepted 34/34 (Dec 15, 2026)

from math import comb


class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        return [comb(rowIndex, j) for j in range(rowIndex + 1)]
