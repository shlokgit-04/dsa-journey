from collections import Counter


class Solution:
    longestPalindrome = lambda self, s: sum(
        c // 2 * 2 for c in Counter(s).values()
    ) + (1 if any(c % 2 for c in Counter(s).values()) else 0)
