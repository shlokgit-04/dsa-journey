# Day 57 — Sunday, December 13, 2026 (dark day)

Problems: LC 344 Reverse String (two pointers), LC 13 Roman to Integer
(strings/hashing), LC 70 Climbing Stairs (DP), LC 169 Majority Element
(hashing), LC 26 Remove Duplicates from Sorted Array (two pointers).

Notes:
- LC 13: the trick is a symbol is subtracted only when it is smaller
  than the one that follows. One-liner form: sum all symbols, then
  subtract twice every symbol smaller than its successor.
- LC 70: rolling Fibonacci. First one-liner draft was off by one
  (reduce over range(n) lands on f(n+1)); fixed to range(n-1) before
  submitting — caught by the local assert, 1836311903 for n=45.
- LC 169: Boyer-Moore vote, plus Counter.most_common as the one-liner.
- LC 26: write-pointer keeps the unique prefix in place; the one-liner
  overwrites nums with sorted(set(nums)) since the input is sorted.
- Tests: day57/test_day57.py, 800 randomized cases over three seeds
  (571-575), all green before any submission.

Submitted on lu_cifer (results appended after the runs below).
