# 1662. Check If Two String Arrays are Equivalent - Accepted 113/113, 0 ms beats 100.00%
class Solution:
    def arrayStringsAreEqual(self, word1: list[str], word2: list[str]) -> bool:
        return ''.join(word1) == ''.join(word2)
