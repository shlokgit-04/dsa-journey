# Day 61 - Thu Dec 17, 2026

**Volume target 10/day, night 3.** All 10 fresh solutions submitted on leetcode.com and Accepted; every verdict read on its own submission page. LC 26 re-solved as a warm-up repeat (362/362, 21:16).

| # | Problem | Submission | Tests | Note |
|---|---------|-----------|-------|------|
| 83 | Remove Duplicates from Sorted List | 2219261471 | 168/168 | recursive one-liner via setattr, 2 ms beats 17.17%, mem 19.10 MB beats 85.76% |
| 104 | Maximum Depth of Binary Tree | 2219263172 | 40/40 | one-liner recursion |
| 122 | Best Time to Buy and Sell Stock II | 2219266377 | 203/203 | greedy one-liner, sum positive day-gaps |
| 459 | Repeated Substring Pattern | 2219268420 | 134/134 | one-liner, s in (s+s)[1:-1] |
| 605 | Can Place Flowers | 2219269142 | 130/130 | greedy one-liner, plant via __setitem__ |
| 557 | Reverse Words in a String III | 2219271782 | 29/29 | one-liner join of reversed words |
| 415 | Add Strings | 2219273094 | 317/317 | digit-add via ord(), carry, no int conversion |
| 1342 | Number of Steps to Reduce a Number to Zero | 2219274262 | 204/204 | bit_count one-liner |
| 1512 | Number of Good Pairs | 2219275261 | 49/49 | Counter one-liner, v*(v-1)//2 |
| 1748 | Sum of Unique Elements | 2219276219 | 73/73 | count-filter one-liner, 1 ms, mem 19.01 MB beats 82.10% |

Local checks before committing: 32/32 PASS (linked-list and tree helpers for 83/104, fresh arrays for the mutating 605 lambda).

Easy 9, Medium 1 (122). Opened but skipped on an already-lit Solved badge: 88, 141, 226, 202, 35, 11, 34, 278, 21, 136, 268, 414, 205, 383, 191, 125.
