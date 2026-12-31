class Solution:
    repeatedSubstringPattern = lambda self, s: s in (s + s)[1:-1]
