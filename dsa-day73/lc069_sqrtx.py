# LC 69 Sqrt(x)
# sub 2227532284: Accepted 1019/1019, 4 ms (59.05%), 19.18 MB (53.70%)
class Solution:
    def mySqrt(self, x: int) -> int:
        return (lambda f: f(f, 0, x))(lambda f, lo, hi: hi if lo > hi else f(f, (lo + hi) // 2 + 1, hi) if ((lo + hi) // 2) * ((lo + hi) // 2) <= x else f(f, lo, (lo + hi) // 2 - 1))
