# LC 152 Maximum Product Subarray
# Track the running max AND min product: a negative number flips
# them, so swap before multiplying. cur_max = max(x, cur_max * x)
# handles the "start fresh at x" case; best keeps the answer.


class Solution:
    def maxProduct(self, nums):
        best = cur_max = cur_min = nums[0]
        for x in nums[1:]:
            if x < 0:
                cur_max, cur_min = cur_min, cur_max
            cur_max = max(x, cur_max * x)
            cur_min = min(x, cur_min * x)
            best = max(best, cur_max)
        return best
