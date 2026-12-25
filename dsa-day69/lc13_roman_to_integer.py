# LC 13 Roman to Integer - Accepted 2224659213 (15 ms)
class Solution:
    def romanToInt(self, s: str) -> int:
        d = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
        return sum(-d[c] if d[c] < d.get(s[i+1], 0) else d[c] for i, c in enumerate(s))
