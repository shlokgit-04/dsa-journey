# Day 58 — Monday, December 14, 2026

Regular day. Three problems: LC 1 Two Sum (hashing), LC 35 Search Insert Position (binary search), LC 88 Merge Sorted Array (two pointers).

- LC 1: value -> index hash; scan for target - n before storing, so the pair uses two distinct indices. Duplicates handled by keeping the LAST index in the precomputed map version used for the one-liner (f[v]=k from enumerate keeps k of the latest duplicate); the readable two_pass version keeps the first.
- LC 35: bisect_left on a sorted distinct list is exactly the insert position.
- LC 88: backward two-pointer merge; nums1's tail slots are written from the largest side, so real data is never clobbered. One-liner form is the append + sort shortcut.

Local tests: day58/test_day58.py, 1500 randomized cases (500 per problem, seeds 581-583). One-liner forms exec-tested against the readable implementations (500 random pairs / inserts / merges each).

## LeetCode submissions (lu_cifer, Mon 14 Dec 2026 21:09-21:12 IST)

- LC 1 Two Sum: 2216996927 Accepted 66/66, 21:09, 3 ms Beats 37.17%, Memory 20.14 MB Beats 63.42% (one-liner: dict two-pass with walrus)
- LC 35 Search Insert Position: 2216998425 Accepted 68/68, 21:11, 0 ms Beats 100.00%, Memory 19.91 MB Beats 12.86% (bisect_left one-liner)
- LC 88 Merge Sorted Array: 2216999543 Accepted 63/63, 21:12, 0 ms Beats 100.00%, Memory 19.06 MB Beats 89.59% (in-place merge from the back, as written in day58/lc88_merge_sorted.py)

3/3 Accepted.
