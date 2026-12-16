class Solution:
    def moveZeroes(self, nums): nums[:] = [x for x in nums if x] + [0] * nums.count(0)
