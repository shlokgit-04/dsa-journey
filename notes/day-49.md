# Day 49

## LC 392 Is Subsequence
Classic two-pointer scan over the target string; every match advances the
pointer into s, and the answer is whether the pointer reached len(s). Works
for empty s (trivially true) and handles repeated letters because the match
is greedy in order.

## LC 11 Container With Most Water
Area = width * min(heights). Start wide (lo, hi) and only move the shorter
side inward: the shorter wall is the bottleneck of every container it
participates in, so no arrangement using it can beat what we already
measured. Track the max along the way.

## LC 287 Find the Duplicate Number
No mutation, O(1) space: binary search on the VALUE range 1..n. Count
entries <= mid; if the count exceeds mid, the duplicate lives in the low
half, so hi = mid, else lo = mid + 1. Converges on the repeated value.
