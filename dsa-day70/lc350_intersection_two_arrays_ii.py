# LC 350 Intersection of Two Arrays II (Accepted, submission 2225284932)
from collections import Counter
class Solution:
    def intersect(self, nums1, nums2):
        c = Counter(nums1)
        out = []
        for x in nums2:
            if c[x] > 0:
                out.append(x)
                c[x] -= 1
        return out
