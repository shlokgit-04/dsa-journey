# LC 326 Power of Three
# 3^19 = 1162261467 is the largest power of 3 under 2^31; n must divide it.
class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        return n > 0 and 1162261467 % n == 0
