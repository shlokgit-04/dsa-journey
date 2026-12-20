# LC 1342. Number of Steps to Reduce a Number to Zero (Easy) - fresh solve
# Verdict (read on the submission page): Accepted 204/204
# Submission 2219274262 - Dec 17 2026 21:38 IST - lu_cifer
# https://leetcode.com/problems/number-of-steps-to-reduce-a-number-to-zero/submissions/2219274262/
class Solution: numberOfSteps = lambda self, num: num and num.bit_length() + bin(num).count('1') - 1
