# LC 605. Can Place Flowers (Easy) - fresh solve
# Verdict (read on the submission page): Accepted 130/130
# Submission 2219269142 - Dec 17 2026 21:31 IST - lu_cifer
# https://leetcode.com/problems/can-place-flowers/submissions/2219269142/
class Solution: canPlaceFlowers = lambda self, f, n: n <= sum((f.__setitem__(i, 1) or 1) for i in range(len(f)) if f[i] == 0 and (i == 0 or f[i-1] == 0) and (i == len(f) - 1 or f[i+1] == 0))
