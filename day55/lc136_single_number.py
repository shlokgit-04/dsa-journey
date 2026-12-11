"""LC 136 Single Number - every element twice but one; XOR folds them away."""


def single_number(nums):
    import functools
    import operator
    return functools.reduce(operator.xor, nums, 0)
