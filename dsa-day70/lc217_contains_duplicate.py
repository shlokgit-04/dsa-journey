# LC 217 Contains Duplicate (Accepted, submission 2225282800)
class Solution:
    def containsDuplicate(self, nums):
        return len(set(nums)) != len(nums)
