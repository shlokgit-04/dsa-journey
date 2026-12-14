"""LC 1 Two Sum (Easy, hashing) - Day 58.

Return indices of the two numbers adding to target. Hash of value -> index;
for each num, check target - num seen before. O(n) time, O(n) space.
"""
from typing import List


def two_sum(nums: List[int], target: int) -> List[int]:
    seen = {}
    for i, n in enumerate(nums):
        if target - n in seen:
            return [seen[target - n], i]
        seen[n] = i
    return []
