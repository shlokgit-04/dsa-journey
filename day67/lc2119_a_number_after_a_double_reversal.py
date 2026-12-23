# 2119. A Number After a Double Reversal - Dec 23, 2026 (Accepted: 2223421099, 0 ms 100%)
class Solution:
    def isSameAfterReversals(self, num: int) -> bool:
        r1 = int(str(num)[::-1])
        return int(str(r1)[::-1]) == num
