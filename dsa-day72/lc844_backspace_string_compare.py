class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        return (lambda f: f(s) == f(t))(lambda x: __import__('functools').reduce(lambda o, c: o[:-1] if c == '#' else o + c, x, ''))
