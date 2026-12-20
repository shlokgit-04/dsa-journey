# LC 1480 Running Sum of 1d Array
class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        from itertools import accumulate
        return list(accumulate(nums))
