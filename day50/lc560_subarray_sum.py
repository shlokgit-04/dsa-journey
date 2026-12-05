# LC 560. Subarray Sum Equals K
# Prefix-sum + hashmap: running sum minus k seen before tells how many
# subarrays ending here sum to k. O(n) time, O(n) space.
from collections import defaultdict


def subarray_sum(nums, k):
    seen = defaultdict(int)
    seen[0] = 1
    total = count = 0
    for n in nums:
        total += n
        count += seen[total - k]
        seen[total] += 1
    return count
