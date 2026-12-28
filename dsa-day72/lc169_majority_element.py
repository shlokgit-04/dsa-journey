class Solution:
    def majorityElement(self, nums):
        return __import__('functools').reduce(lambda a, n: (n, 1) if a[1] == 0 else (a[0], a[1] + (1 if n == a[0] else -1)), nums, (None, 0))[0]
