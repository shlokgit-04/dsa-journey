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

## LeetCode submissions (lu_cifer, Sun 13 Dec 2026 21:11-21:16 IST)
- LC 344 Reverse String: 2216255582 Accepted 477/477, 21:11, 1 ms Beats 84.97%, Memory 23.31 MB Beats 69.75% (reverseString = lambda self, s: s.reverse())
- LC 13 Roman to Integer: 2216256431 Accepted 3999/3999, 21:12, 6 ms Beats 79.77%, Memory 19.34 MB Beats 5.04% (sum - 2*sum of pairs where left < right)
- LC 70 Climbing Stairs: 2216257428 Accepted 45/45, 21:13, 0 ms Beats 100.00%, Memory 19.07 MB Beats 82.10% (fib via functools.reduce, f(45)=1836311903 verified)
- LC 169 Majority Element: 2216258218 Accepted 59/59, 21:15, 6 ms Beats 89.84%, Memory 21.70 MB Beats 11.45% (Counter(nums).most_common(1)[0][0])
- LC 26 Remove Duplicates from Sorted Array: 2216258971 Accepted 362/362, 21:16, 2 ms Beats 51.21%, Memory 20.53 MB Beats 13.51% ((nums.__setitem__(slice(None), sorted(set(nums))), len(set(nums)))[1])

Day 57 final: 5/5 Accepted, each verdict read on its own submission page.
