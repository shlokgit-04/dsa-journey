# 1672. Richest Customer Wealth - Accepted 36/36, 0 ms beats 100.00%
class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        return max(sum(row) for row in accounts)
