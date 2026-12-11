"""LC 53 Maximum Subarray - Kadane as a reduce one-liner (matches the LeetCode submission)."""


def max_subarray(nums):
    import functools
    return functools.reduce(
        lambda a, x: (max(a[0], max(x, a[1] + x)), max(x, a[1] + x)),
        nums[1:],
        (nums[0], nums[0]),
    )[0]


class Solution:
    def maxSubArray(self, nums: list[int]) -> int: return __import__('functools').reduce(lambda a, x: (max(a[0], max(x, a[1] + x)), max(x, a[1] + x)), nums[1:], (nums[0], nums[0]))[0]
