# Day 48

Three problems: binary-search bounds, 2D matrix binary search, two pointers
with one free deletion.

## LC 34 Find First and Last Position
Two runs of the same binary search, parameterised by bias. When nums[mid]
equals the target, don't stop: record it and keep squeezing (hi = mid - 1 for
the leftmost hit, lo = mid + 1 for the rightmost). The recorded answer is the
boundary you last saw. O(log n), two passes, no linear scan.

## LC 74 Search a 2D Matrix
Each row is sorted and rows stack monotonically, so the matrix flattens into
one sorted array of r*c entries. Binary search that virtual array and decode
mid back to matrix[mid // cols][mid % cols]. Zero extra allocation.

## LC 680 Valid Palindrome II
Match from both ends; at the first mismatch you get exactly one deletion to
spend. Check both spends (drop the left char, drop the right char) and require
one full clean pass afterward. Returning the pair (lo, hi) from the helper
keeps both indices available; returning only the left index loses the right
one and breaks the second attempt.

## Takeaways
- "Find the boundary, not the element": equality is not the exit in biased
  binary search, it is a checkpoint.
- A flattened index is the cheapest way to binary-search a grid that is
  sorted row-wise and row-stacked.
- When a helper can fail in two coordinates, return both; half a failure
  reason is no reason.
