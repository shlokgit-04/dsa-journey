# LC 14 Longest Common Prefix - Accepted 2224659579 (0 ms)
import itertools
class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        return ''.join(c[0] for c in itertools.takewhile(lambda cs: len(set(cs)) == 1, zip(*strs))) if strs else ''
