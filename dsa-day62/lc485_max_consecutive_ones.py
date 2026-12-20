# LC 485 Max Consecutive Ones
class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        best = run = 0
        for x in nums:
            run = run + 1 if x else 0
            best = max(best, run)
        return best
