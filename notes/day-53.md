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
