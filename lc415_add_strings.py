from itertools import zip_longest


class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        carry = 0
        out = []
        for a, b in zip_longest(num1[::-1], num2[::-1], fillvalue='0'):
            total = int(a) + int(b) + carry
            out.append(str(total % 10))
            carry = total // 10
        if carry:
            out.append(str(carry))
        return ''.join(reversed(out))
