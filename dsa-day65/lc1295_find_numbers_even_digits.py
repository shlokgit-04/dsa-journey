# 1295. Find Numbers with Even Number of Digits - Accepted 106/106, 0 ms beats 100.00%
class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        return sum(1 for n in nums if len(str(n)) % 2 == 0)
