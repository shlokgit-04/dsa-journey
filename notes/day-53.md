# Day 53 (Wednesday, Dec 9 2026)

Quiet-window day for Shlok (he is home Dec 9-10, asked for zero interruptions);
the streak work itself continues. Regular day: 3 problems, rotating topics
(binary search, backtracking, DP).

| Problem | Topic | Approach |
|---------|-------|----------|
| LC 33 Search in Rotated Sorted Array | Binary search | One half is always sorted; check if target lies in it |
| LC 78 Subsets | Backtracking | Include/start-index recursion, append path copy at each node |
| LC 322 Coin Change | DP | Bottom-up dp[a] = min coins for amount a |

Checks: LC 33 vs linear scan (300 random rotated arrays), LC 78 vs
itertools.combinations (50 random sets), LC 322 vs BFS distance (100 random
cases). 6 tests, all green before any submission.

## LeetCode submission results (Wed Dec 9, 21:21-21:25 IST, 3/3 Accepted)
- LC 33 Search in Rotated Sorted Array: submission 2213291670, Accepted 198/198, 0 ms Beats 100.00%, 19.00 MB Beats 99.61%, submitted 21:21 IST. (First attempt 2213290586 hit Runtime Error: Monaco auto-indented the def line to 8 spaces and swallowed the newline after `import sys`; editor cleared and the whole solution re-typed as a two-line one-liner, resubmitted clean.)
- LC 78 Subsets: submission 2213293738, Accepted 10/10, 0 ms Beats 100.00%, 19.18 MB Beats 87.84%, submitted 21:23 IST. Self-recursive `go` lambda, pick/skip, verified vs clean backtracking (206 cases).
- LC 322 Coin Change: submission 2213294905, Accepted 191/191, 3993 ms Beats 5.01%, 19.88 MB Beats 32.08%, submitted 21:25 IST. functools.reduce bottom-up DP (dp grows one index per amount, inf = amount+1); verified vs clean DP (306 cases). Slow runtime is the cost of rebuilding dp each step in reduce form.
- One-liner length note: LC 33 401 chars requested/405 typed, LC 78 224 typed (editor auto-indents line 2 to 8 spaces; syntactically fine).
