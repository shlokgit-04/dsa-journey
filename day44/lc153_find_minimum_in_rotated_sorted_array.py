# LC 153 Find Minimum in Rotated Sorted Array
# Binary search against the RIGHT end. If nums[mid] > nums[hi],
# the minimum lives strictly right of mid; otherwise mid itself
# could be the minimum, so keep it by setting hi = mid.
# Loops until one element is left: that element is the minimum.


class Solution:
    def findMin(self, nums):
        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        return nums[lo]
