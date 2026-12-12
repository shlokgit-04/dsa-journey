"""LC 283 Move Zeroes (Easy) — day 56, two pointers / array ops.

Submitted form on LeetCode (one-liner, stable sort by "is zero"):
    class Solution: moveZeroes = lambda self, a: a.sort(key=lambda x: x == 0)
Sorts zeros to the end in place; Python's sort is stable, so relative
order of the non-zero elements is preserved.
"""


class Solution:
    moveZeroes = lambda self, a: a.sort(key=lambda x: x == 0)
