# LC 26 Remove Duplicates from Sorted Array
# sub 2227527057: Accepted 362/362, 1 ms (82.18%), 20.29 MB (83.88%)
class Solution: removeDuplicates = lambda self, nums: (nums.__setitem__(slice(None), sorted(set(nums))), len(set(nums)))[1]
