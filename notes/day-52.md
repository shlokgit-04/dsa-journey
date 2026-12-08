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
