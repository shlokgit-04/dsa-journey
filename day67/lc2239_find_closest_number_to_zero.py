# 2239. Find Closest Number to Zero - Dec 23, 2026 (Accepted: 2223421564, 8 ms)
# tie -> larger wins: min with key (abs, -x)
class Solution:
    def findClosestNumber(self, nums: list[int]) -> int:
        return min(nums, key=lambda x: (abs(x), -x))
