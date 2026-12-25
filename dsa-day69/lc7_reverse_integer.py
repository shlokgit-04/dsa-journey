# LC 7 Reverse Integer - Accepted 2224655214 (0 ms)
class Solution:
    def reverse(self, x: int) -> int:
        s = -1 if x < 0 else 1; n = abs(x); r = int(str(n)[::-1]) * s
        return r if -2**31 <= r < 2**31 else 0
