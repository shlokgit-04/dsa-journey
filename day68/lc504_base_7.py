class Solution:
    def convertToBase7(self, num: int) -> str:
        if num == 0:
            return "0"
        n, sign = abs(num), "-" if num < 0 else ""
        digits = ""
        while n:
            digits = str(n % 7) + digits
            n //= 7
        return sign + digits
