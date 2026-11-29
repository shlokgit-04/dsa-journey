# LC 290 Word Pattern
# Two-way bijection: map pattern chars to words AND words to
# pattern chars. setdefault plants the first pairing and returns
# the existing one, so any mismatch on a repeat fails the pattern.
# Length mismatch short-circuits first (e.g. "abba" vs "dog cat").


class Solution:
    def wordPattern(self, pattern, s):
        words = s.split()
        if len(words) != len(pattern):
            return False
        p2w, w2p = {}, {}
        for p, w in zip(pattern, words):
            if p2w.setdefault(p, w) != w or w2p.setdefault(w, p) != p:
                return False
        return True
