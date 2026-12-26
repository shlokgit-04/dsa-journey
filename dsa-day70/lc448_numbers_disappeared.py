# LC 448 Find All Numbers Disappeared in an Array (Accepted, submission 2225285459)
class Solution:
    def findDisappearedNumbers(self, nums):
        s = set(nums)
        return [i for i in range(1, len(nums) + 1) if i not in s]
