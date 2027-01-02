import math
class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        return math.isqrt(num) ** 2 == num
