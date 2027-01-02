class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        return [next((nums2[j] for j in range(nums2.index(x) + 1, len(nums2)) if nums2[j] > x), -1) for x in nums1]
