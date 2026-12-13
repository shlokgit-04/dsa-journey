"""LC 344 Reverse String (Easy) — day 57, two pointers.

In-place reversal with two indices closing in from both ends.
One-liner form (submitted): reverseString = lambda self, s: s.reverse()
"""
from typing import List


def reverse_string(s: List[str]) -> None:
    l, r = 0, len(s) - 1
    while l < r:
        s[l], s[r] = s[r], s[l]
        l += 1
        r -= 1
