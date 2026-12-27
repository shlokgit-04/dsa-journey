# LC 290 Word Pattern
# Same bijection discipline as isomorphic strings, on words.
class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()
        if len(words) != len(pattern):
            return False
        m1, m2 = {}, {}
        for a, b in zip(pattern, words):
            if a in m1 and m1[a] != b:
                return False
            if b in m2 and m2[b] != a:
                return False
            m1[a] = b
            m2[b] = a
        return True
