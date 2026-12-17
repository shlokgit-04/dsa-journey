# LC 83. Remove Duplicates from Sorted List (Easy) - fresh solve
# Verdict (read on the submission page): Accepted 168/168, 2 ms beats 17.17%, 19.10 MB beats 85.76%
# Submission 2219261471 - Dec 17 2026 21:20 IST - lu_cifer
# https://leetcode.com/problems/remove-duplicates-from-sorted-list/submissions/2219261471/
class Solution: deleteDuplicates = lambda self, head: (lambda f: f(f, head)) (lambda f, h: h if not h or not h.next else ((f(f, h.next)) if h.val == h.next.val else (setattr(h, 'next', f(f, h.next)) or h)))
