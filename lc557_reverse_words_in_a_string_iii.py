class Solution:
    reverseWords = lambda self, s: ' '.join(w[::-1] for w in s.split())
