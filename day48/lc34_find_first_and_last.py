class Solution:
    def searchRange(self, nums, target):
        def bound(left_bias):
            lo, hi = 0, len(nums) - 1
            ans = -1
            while lo <= hi:
                mid = (lo + hi) // 2
                if nums[mid] > target:
                    hi = mid - 1
                elif nums[mid] < target:
                    lo = mid + 1
                else:
                    ans = mid
                    if left_bias:
                        hi = mid - 1
                    else:
                        lo = mid + 1
            return ans

        return [bound(True), bound(False)]
