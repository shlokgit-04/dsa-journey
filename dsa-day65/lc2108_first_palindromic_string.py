# 2108. Find First Palindromic String in the Array - Accepted 266/266, 0 ms beats 100.00%
class Solution:
    def firstPalindrome(self, words: list[str]) -> str:
        for w in words:
            if w == w[::-1]:
                return w
        return ''
