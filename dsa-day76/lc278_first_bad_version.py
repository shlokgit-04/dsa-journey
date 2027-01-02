# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        lo, hi = 1, n
        while lo < hi: lo, hi = ((lo + hi) // 2 + 1, hi) if not isBadVersion((lo + hi) // 2) else (lo, (lo + hi) // 2)
        return lo
