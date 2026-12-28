class Solution:
    reverseVowels = lambda self, s: (lambda v: "".join(c if c not in "aeiouAEIOU" else v.pop() for c in s))(list(c for c in s if c in "aeiouAEIOU"))
