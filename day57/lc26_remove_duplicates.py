"""LC 26 Remove Duplicates from Sorted Array (Easy) — day 57, two pointers.

Write-pointer k keeps the unique prefix; each new value != previous
unique gets written at k and k advances.
One-liner form: nums[:] = sorted(set(nums)), return len(set(nums)) —
the input is sorted, so sorted(set) is exactly the unique prefix.
"""
from typing import List


def remove_duplicates(nums: List[int]) -> int:
    k = 0
    for x in nums:
        if k == 0 or nums[k - 1] != x:
            nums[k] = x
            k += 1
    return k
