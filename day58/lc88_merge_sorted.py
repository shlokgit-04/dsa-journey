"""LC 88 Merge Sorted Array (Easy, two pointers) - Day 58.

nums1 has m real entries + n trailing slots; merge nums2 in place.
Walk backwards from the largest so writes never clobber unread data.
O(m+n) time, O(1) space.
"""
from typing import List


def merge(nums1: List[int], m: int, nums2: List[int], n: int) -> None:
    i, j, k = m - 1, n - 1, m + n - 1
    while j >= 0:
        if i >= 0 and nums1[i] > nums2[j]:
            nums1[k] = nums1[i]
            i -= 1
        else:
            nums1[k] = nums2[j]
            j -= 1
        k -= 1
