"""LC 35 Search Insert Position (Easy, binary search) - Day 58.

Sorted distinct nums, return index of target or the index it would
occupy. bisect_left gives exactly that insertion point. O(log n).
"""
from bisect import bisect_left
from typing import List


def search_insert(nums: List[int], target: int) -> int:
    return bisect_left(nums, target)
