# LC 415. Add Strings (Easy) - fresh solve
# Verdict (read on the submission page): Accepted 317/317
# Submission 2219273094 - Dec 17 2026 21:36 IST - lu_cifer
# https://leetcode.com/problems/add-strings/submissions/2219273094/
class Solution: addStrings = lambda self, a, b: (lambda f: f(f, a, b, '', 0)) (lambda f, a, b, o, c: o if not a and not b and not c else f(f, a[:-1], b[:-1], str(((ord(a[-1]) if a else 48) + (ord(b[-1]) if b else 48) - 96 + c) % 10) + o, ((ord(a[-1]) if a else 48) + (ord(b[-1]) if b else 48) - 96 + c) // 10))
