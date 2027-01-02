import functools
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        return functools.reduce(lambda ab, x: (max(ab[0], max(x, ab[1] + x)), max(x, ab[1] + x)), nums[1:], (nums[0], nums[0]))[0]
