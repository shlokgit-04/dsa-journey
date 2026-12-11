"""LC 136 Single Number - one-liner (matches the LeetCode submission)."""


def single_number(nums):
    import functools
    import operator
    return functools.reduce(operator.xor, nums, 0)


class Solution:
    def singleNumber(self, nums: list[int]) -> int: return __import__('functools').reduce(lambda a, b: a ^ b, nums, 0)
