# LC 674 Longest Continuous Increasing Subsequence
# One pass: extend the run on each strictly increasing step, reset otherwise.
class Solution:
    def findLengthOfLCIS(self, nums: list[int]) -> int:
        best = cur = 1
        for i in range(1, len(nums)):
            cur = cur + 1 if nums[i] > nums[i - 1] else 1
            best = max(best, cur)
        return best
