class Solution:
    def passThePillow(self, n: int, time: int) -> int:
        if n == 1:
            return 1
        r = time % (2 * (n - 1))
        return r + 1 if r < n else 2 * n - 1 - r
