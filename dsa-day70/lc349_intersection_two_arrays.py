# LC 349 Intersection of Two Arrays (Accepted, submission 2225284499)
class Solution:
    def intersection(self, nums1, nums2):
        return list(set(nums1) & set(nums2))
