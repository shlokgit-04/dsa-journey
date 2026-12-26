# LC 268 Missing Number (Accepted, submission 2225284009)
class Solution:
    def missingNumber(self, nums):
        n = len(nums)
        return n * (n + 1) // 2 - sum(nums)
