# LC 27 Remove Element
# sub 2227527868: Accepted 116/116, 0 ms (100%), 19.02 MB (82.32%)
class Solution:
    def removeElement(self, nums, val):
        k = 0
        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1
        return k
