# LC 217 Contains Duplicate (easy, hashing)
# https://leetcode.com/problems/contains-duplicate/
# Submission 2217780397 - Accepted 80/80, 12 ms (Dec 15, 2026)


class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        return len(set(nums)) != len(nums)
