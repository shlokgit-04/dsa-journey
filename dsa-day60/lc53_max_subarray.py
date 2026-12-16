class Solution:
    def maxSubArray(self, nums): return max(__import__('itertools').accumulate(nums, lambda a, n: max(n, a + n)))
