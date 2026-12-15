# LC 27 Remove Element (easy, two pointers)
# https://leetcode.com/problems/remove-element/
# Submission 2217783685 - Accepted 116/116, 0 ms beats 100% (Dec 15, 2026)


class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        k = 0
        for x in nums:
            if x != val:
                nums[k] = x
                k += 1
        return k
