# LC 1920 Build Array from Permutation - ans[i] = nums[nums[i]]
class Solution:
    def buildArray(self, nums: list[int]) -> list[int]:
        return [nums[nums[i]] for i in range(len(nums))]
