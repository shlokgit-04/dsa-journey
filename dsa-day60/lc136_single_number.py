import functools, operator
class Solution:
    def singleNumber(self, nums): return functools.reduce(operator.xor, nums, 0)
