# Day 44 (Sun Nov 29, 2026)

Set: LC 278 First Bad Version, LC 153 Find Minimum in Rotated Sorted Array, LC 290 Word Pattern, LC 389 Find the Difference, LC 152 Maximum Product Subarray.

## LC 278 First Bad Version
Pure binary search on the boundary: bad is monotone (once bad, always bad), so `hi = mid` on a bad probe and `lo = mid + 1` otherwise. Loop until lo == hi. Testing caught a test-side bug, not a solution bug: asking for the first bad in n=1 when the bad version is 4 is invalid input (n >= bad always), so the assert had to go.

## LC 153 Find Minimum in Rotated Sorted Array
Compare nums[mid] against nums[hi], not nums[lo]: if mid is bigger than the right end, the rotation point (and the minimum) is strictly to the right; otherwise mid could itself be the minimum, so hi = mid keeps it. Comparing against the left end breaks on non-rotated arrays. Loop until one element remains.

## LC 290 Word Pattern
Needs a two-way bijection, not just one map: "abba"/"dog dog dog dog" passes a single pattern-to-word map but is wrong. setdefault does double duty (plants the first pairing, returns it on repeats) so one line checks both directions.

## LC 389 Find the Difference
Counter subtraction is the whole idea: the shuffled-plus-one-char string differs from the original by exactly one counter entry. popitem() reads the leftover out. Works when the extra char repeats (counts, not membership).

## LC 152 Maximum Product Subarray
The negative-number trap: a running minimum can become the maximum after multiplying by a negative, so track BOTH cur_max and cur_min and swap them before multiplying when x < 0. cur_max = max(x, cur_max * x) covers the restart-at-x case. All-negative arrays pin it down: even count pairs up, odd count keeps a negative best.

## Takeaways
- Binary search variants differ in what you compare against: version boundary compares mid's status, rotated-array minimum compares mid against the RIGHT end.
- One-directional maps miss bijection bugs; word pattern needs both directions.
- Products (unlike sums) force tracking the min alongside the max because sign flips invert the ordering.
