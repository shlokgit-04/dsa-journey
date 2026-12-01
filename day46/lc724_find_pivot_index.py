# LC 724 Find Pivot Index
# Total sum minus prefix (everything before i) minus nums[i] itself
# equals the right sum at i. Keep a running left sum while scanning:
# right = total - left - nums[i]. First index where left == right wins,
# leftmost for ties; the running left is updated AFTER the check.


class Solution:
    def pivotIndex(self, nums):
        total = sum(nums)
        left = 0
        for i, n in enumerate(nums):
            if left == total - left - n:
                return i
            left += n
        return -1
