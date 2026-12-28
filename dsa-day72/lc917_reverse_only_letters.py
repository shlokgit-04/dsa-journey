class Solution:
    def reverseOnlyLetters(self, s: str) -> str:
        v = [c for c in s[::-1] if c.isalpha()]
        return ''.join(c if not c.isalpha() else v.pop() for c in s)
