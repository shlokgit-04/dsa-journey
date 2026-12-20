# LC 1512. Number of Good Pairs (Easy) - fresh solve
# Verdict (read on the submission page): Accepted 49/49
# Submission 2219275261 - Dec 17 2026 21:39 IST - lu_cifer
# https://leetcode.com/problems/number-of-good-pairs/submissions/2219275261/
class Solution: numIdenticalPairs = lambda self, nums: sum(v*(v-1)//2 for v in __import__('collections').Counter(nums).values())
