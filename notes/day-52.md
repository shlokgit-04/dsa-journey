# Day 52 (Tuesday dark-ish, Dec 8 2026)

Dark squares come from breadth + honest failures logged, so tonight: two quick
array/hash warmups and one DP that needed a brute-force cross-check.

| Day 52 problems |
| --- |
| LC 896 Monotonic Array | `all(inc) or all(dec)`; note single-element and flat arrays count as monotonic |
| LC 383 Ransom Note | Counter subtraction: build the note's needs, subtract the magazine's supply, everything left must be <= 0 |
| LC 91 Decode Ways | rolling two-var DP: ways(i) = ways(i-1) if s[i] != '0', plus ways(i-2) if the pair is 10-26; leading zero kills the string |

LC 91 was checked against a recursive brute force on 20 random digit strings
(leading zeros included) before trusting the O(1)-space version.

## LeetCode submissions (lu_cifer, Tue Dec 8 2026)

| # | Problem | Submission | Result | Time | Memory | When |
|---|---------|-----------|--------|------|--------|------|
| 896 | Monotonic Array | [2212470191](https://leetcode.com/problems/monotonic-array/submissions/2212470191/) | Accepted 371/371 | 20 ms beats 88.92% | 31.32 MB beats 62.03% | 21:14 IST |
| 383 | Ransom Note | [2212471073](https://leetcode.com/problems/ransom-note/submissions/2212471073/) | Accepted 131/131 | 18 ms beats 78.56% | 19.38 MB beats 94.09% | 21:15 IST |
| 91 | Decode Ways | [2212473543](https://leetcode.com/problems/decode-ways/submissions/2212473543/) | Accepted 269/269 | 0 ms beats 100.00% | 19.31 MB beats 24.44% | 21:18 IST |

Notes: LC 91 editor typing kept compounding auto-indent on the multi-line draft
(wrong indent from line 10 on, get_value empty), so the submitted version is a
two-line one-liner (functools.reduce over (prev1, prev2), verified locally
against the recursive brute force before submit: 11 named cases + 300 random
strings, seed 7). LeetCode reports its runtime as 0 ms, beats 100.00%.
LC 896 at 20 ms is slower than the 3 ms bucket the chart guessed earlier;
the submission page is the record.
