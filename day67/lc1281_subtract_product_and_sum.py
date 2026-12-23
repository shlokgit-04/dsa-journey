# 1281. Subtract the Product and Sum of Digits of an Integer - Dec 23, 2026 (Accepted: 2223424680, 0 ms 100%)
class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        d = [int(c) for c in str(n)]
        p = 1
        for x in d:
            p *= x
        return p - sum(d)
