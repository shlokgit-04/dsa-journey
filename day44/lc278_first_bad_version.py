# LC 278 First Bad Version
# Binary search on the version range: if mid is bad, the first bad
# is at mid or before it, so pull hi down to mid; otherwise search
# the right half. Loop ends when lo == hi, the first bad version.
# NOTE for the LeetCode submit: the judged file calls the problem's
# own isBadVersion API; this local copy carries a stub so tests run.


def isBadVersion(version):
    return version >= BAD_VERSION


BAD_VERSION = 4


class Solution:
    def firstBadVersion(self, n):
        lo, hi = 1, n
        while lo < hi:
            mid = (lo + hi) // 2
            if isBadVersion(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
