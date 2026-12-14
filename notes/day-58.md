# Day 58 — Monday, December 14, 2026

Regular day. Three problems: LC 1 Two Sum (hashing), LC 35 Search Insert Position (binary search), LC 88 Merge Sorted Array (two pointers).

- LC 1: value -> index hash; scan for target - n before storing, so the pair uses two distinct indices. Duplicates handled by keeping the LAST index in the precomputed map version used for the one-liner (f[v]=k from enumerate keeps k of the latest duplicate); the readable two_pass version keeps the first.
- LC 35: bisect_left on a sorted distinct list is exactly the insert position.
- LC 88: backward two-pointer merge; nums1's tail slots are written from the largest side, so real data is never clobbered. One-liner form is the append + sort shortcut.

Local tests: day58/test_day58.py, 1500 randomized cases (500 per problem, seeds 581-583). One-liner forms exec-tested against the readable implementations (500 random pairs / inserts / merges each).
