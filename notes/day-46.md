# Day 46

Five problems: hashing, trees, prefix sums, sliding window, bit DP.

## LC 205 Isomorphic Strings
Map both directions at once. One dict from s-char to t-char and one the other
way; on each pair, a contradiction in either map means not isomorphic. The
reverse map is what stops "ab" -> "aa" from passing (two s-chars would claim
the same t-char).

## LC 572 Subtree of Another Tree
Walk every node of the big tree and ask "is the tree rooted here identical to
subRoot?" Equality is same value, same nulls, recurse both children. First
match wins; otherwise keep descending. Worst case O(m*n).

## LC 724 Find Pivot Index
Prefix-sum in disguise. Right side of i is `total - left - nums[i]`; keep a
running `left` and return the first i where they match. Update `left` after the
check so nums[i] itself is excluded.

## LC 3 Longest Substring Without Repeating Characters
Sliding window keyed by last-seen index. When the incoming char was seen at or
past the window start, jump start to just after it. Window length is
`i - start + 1`. O(n).

## LC 338 Counting Bits
`bits[i] = bits[i >> 1] + (i & 1)`: drop the low bit (already computed) and add
it back. Bottom-up fill, O(n) time and space.

## Takeaways
- Two-way maps catch asymmetric relations that a one-way map misses.
- Subtree/equality checks are the same recursion with a different root policy.
- "Left sum vs right sum" wants a running prefix, not two arrays.
- A sliding window is a start index plus a lookup of last-seen positions.
- Bit-count DP reuses the value at `i >> 1`; every bit problem tends to halve.
