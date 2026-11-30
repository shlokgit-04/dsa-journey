# LC 283 Move Zeroes
# Two writes, no extra list: copy every nonzero element forward to the
# next free slot (the write index moves only on nonzeros), then fill
# the tail with zeroes. Relative order of nonzeros is preserved.


class Solution:
    def moveZeroes(self, nums):
        write = 0
        for x in nums:
            if x != 0:
                nums[write] = x
                write += 1
        for i in range(write, len(nums)):
            nums[i] = 0
        return nums
