# LC 58 Length of Last Word (easy, string)
# https://leetcode.com/problems/length-of-last-word/
# Submission 2217781877 - Accepted 60/60, 1 ms (Dec 15, 2026)


class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        words = s.split()
        return len(words[-1]) if words else 0
