# 1528. Shuffle String - Dec 23, 2026 (Accepted: 2223423631, 0 ms 100%)
class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        res = [''] * len(s)
        for i, c in zip(indices, s):
            res[i] = c
        return ''.join(res)
