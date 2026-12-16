# LC 349 Intersection of Two Arrays (easy, hashing)
# https://leetcode.com/problems/intersection-of-two-arrays/
# Submission 2217781122 - Accepted 57/57, 0 ms beats 100% (Dec 15, 2026)


class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        return list(set(nums1) & set(nums2))
