# 1859. Sorting the Sentence - Accepted 45/45, 0 ms beats 95.28%
class Solution:
    def sortSentence(self, s: str) -> str:
        return ' '.join(w[:-1] for w in sorted(s.split(), key=lambda w: int(w[-1])))
