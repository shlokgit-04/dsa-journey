class Solution:
    def productExceptSelf(self, nums): return [l * r for l, r in zip(__import__('itertools').accumulate(nums, __import__('operator').mul, initial=1), list(reversed(list(__import__('itertools').accumulate(list(reversed(nums)), __import__('operator').mul, initial=1))))[1:])]
