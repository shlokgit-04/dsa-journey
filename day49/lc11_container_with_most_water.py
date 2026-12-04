class Solution:
    def maxArea(self, height):
        lo, hi = 0, len(height) - 1
        best = 0
        while lo < hi:
            area = (hi - lo) * min(height[lo], height[hi])
            if area > best:
                best = area
            if height[lo] < height[hi]:
                lo += 1
            else:
                hi -= 1
        return best
