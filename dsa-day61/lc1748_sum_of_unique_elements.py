# LC 1748. Sum of Unique Elements (Easy) - fresh solve
# Verdict (read on the submission page): Accepted 73/73, 1 ms, 19.01 MB beats 82.10%
# Submission 2219276219 - Dec 17 2026 21:41 IST - lu_cifer
# https://leetcode.com/problems/sum-of-unique-elements/submissions/2219276219/
class Solution: sumOfUnique = lambda self, nums: sum(x for x in nums if nums.count(x) == 1)
