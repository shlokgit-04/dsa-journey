# 693. Binary Number with Alternating Bits - Dec 23, 2026 (Accepted: 2223414412, 0 ms 100%)
class Solution:
    def hasAlternatingBits(self, n: int) -> bool:
        x = n ^ (n >> 1)
        return x & (x + 1) == 0
