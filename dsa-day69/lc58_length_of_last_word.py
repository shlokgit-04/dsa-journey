# LC 58 Length of Last Word - Accepted 2224660365 (0 ms)
class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        return len(s.split()[-1])
