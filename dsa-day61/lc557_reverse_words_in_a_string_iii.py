# LC 557. Reverse Words in a String III (Easy) - fresh solve
# Verdict (read on the submission page): Accepted 29/29
# Submission 2219271782 - Dec 17 2026 21:35 IST - lu_cifer
# https://leetcode.com/problems/reverse-words-in-a-string-iii/submissions/2219271782/
class Solution: reverseWords = lambda self, s: ' '.join(w[::-1] for w in s.split())
