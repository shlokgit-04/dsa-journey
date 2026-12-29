# LC 35 Search Insert Position
# sub 2227531873: Accepted 68/68, 0 ms (100%), 19.88 MB (42.88%)
class Solution: searchInsert = lambda self, nums, target: __import__('bisect').bisect_left(nums, target)
