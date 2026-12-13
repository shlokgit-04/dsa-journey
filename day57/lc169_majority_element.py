"""LC 169 Majority Element (Easy) — day 57, hashing / arrays.

Boyer-Moore vote: keep a candidate, +1 on match, -1 on miss; a true
majority (> n/2) always survives the cancel-out.
One-liner form: Counter(nums).most_common(1)[0][0].
"""
from typing import List
from collections import Counter


def majority_element(nums: List[int]) -> int:
    cand, count = None, 0
    for n in nums:
        if count == 0:
            cand = n
        count += 1 if n == cand else -1
    return cand


def majority_element_counter(nums: List[int]) -> int:
    return Counter(nums).most_common(1)[0][0]
