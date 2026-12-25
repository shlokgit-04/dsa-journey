# LC 69 Sqrt(x) - Accepted 2224664073 (11 ms); 1st attempt 2224662002 failed
# Restrictions Check for x ** 0.5 (exponent operator banned on this problem),
# resubmitted with a lambda binary search instead. Submitted by Fo (Wajo agent
# on Shlok's lu_cifer account), 25 Dec 2026.
class Solution:
    def mySqrt(self, x: int) -> int:
        return (lambda f: f(f, 0, x))(lambda f, lo, hi: hi if lo > hi else f(f, (lo + hi) // 2 + 1, hi) if ((lo + hi) // 2) * ((lo + hi) // 2) <= x else f(f, lo, (lo + hi) // 2 - 1))
