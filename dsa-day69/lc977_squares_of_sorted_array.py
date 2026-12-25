# LC 977 Squares of a Sorted Array - Accepted 2224656758 (9 ms)
class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        return sorted(x * x for x in nums)
