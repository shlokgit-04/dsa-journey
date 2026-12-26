# LC 387 First Unique Character in a String (Accepted, submission 2225286936)
from collections import Counter
class Solution:
    def firstUniqChar(self, s):
        counts = Counter(s)
        for i, ch in enumerate(s):
            if counts[ch] == 1:
                return i
        return -1
