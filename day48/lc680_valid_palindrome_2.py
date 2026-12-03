class Solution:
    def validPalindrome(self, s):
        def mismatch(lo, hi):
            while lo < hi:
                if s[lo] != s[hi]:
                    return lo, hi
                lo += 1
                hi -= 1
            return -1, -1

        i, j = mismatch(0, len(s) - 1)
        if i == -1:
            return True
        return (mismatch(i + 1, j)[0] == -1
                or mismatch(i, j - 1)[0] == -1)
