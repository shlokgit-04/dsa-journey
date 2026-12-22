# LC 1796 Second Largest Digit in a String
class Solution:
    def secondHighest(self, s: str) -> int:
        digits = {int(c) for c in s if c.isdigit()}
        return sorted(digits)[-2] if len(digits) >= 2 else -1
