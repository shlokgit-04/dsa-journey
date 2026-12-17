# LC 459. Repeated Substring Pattern (Easy) - fresh solve
# Verdict (read on the submission page): Accepted 134/134
# Submission 2219268420 - Dec 17 2026 21:30 IST - lu_cifer
# https://leetcode.com/problems/repeated-substring-pattern/submissions/2219268420/
class Solution: repeatedSubstringPattern = lambda self, s: s in (s + s)[1:-1]
