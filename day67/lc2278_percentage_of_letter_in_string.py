# 2278. Percentage of Letter in String - Dec 23, 2026 (Accepted: 2223422388, 0 ms 100%)
class Solution:
    def percentageLetter(self, s: str, letter: str) -> int:
        return s.count(letter) * 100 // len(s)
