# Day 51 (Sunday dark day, 5 problems)

## LC 48 Rotate Image
Transpose across the main diagonal (swap (i, j) with (j, i) for j > i),
then reverse each row. The two moves compose into a clockwise 90-degree
rotation, all in place with no extra matrix.

## LC 448 Find All Numbers Disappeared in an Array
Mark-as-negative trick: for every value v, negate nums[|v|-1]. Whatever
index is still positive belongs to a number that never showed up. O(n)
time, O(1) extra space.

## LC 5 Longest Palindromic Substring
Expand around center: every palindrome has a center, so check the 2n-1
centers (each character and each gap), widening while both ends match and
keeping the widest hit. O(n^2) time, O(1) space.

## LC 617 Merge Two Binary Trees
Walk both trees together: where both nodes exist, sum the values and
recurse into both children; where only one exists, that whole subtree
falls through unchanged.

## LC 55 Jump Game
Greedy farthest-reachable sweep: walk the array keeping the farthest
index reachable so far; an index beyond reach means the end is blocked.
One pass, no DP table.

## LeetCode submissions (lu_cifer, Sun Dec 6 2026)

| Problem | Submission | Result | Time | Memory | When (IST) |
| --- | --- | --- | --- | --- | --- |
| LC 48 Rotate Image | 2210877795 | Accepted 21/21 | - | - | 21:17 |
| LC 448 Disappeared Numbers | 2210878321 | Accepted 35/35 | - | - | 21:17 |
| LC 5 Longest Palindromic Substring | 2210880977 | Accepted 145/145 | 823 ms Beats 27.94% | 19.11 MB Beats 68.78% | 21:21 (att1 2210879808 Runtime Error: typed code lost one closing paren, "'(' was never closed") |
| LC 617 Merge Two Binary Trees | 2210882693 | Accepted 182/182 | 3 ms Beats 39.91% | 19.45 MB Beats 45.84% | 21:24 |
| LC 55 Jump Game | 2210883225 | Accepted 178/178 | 33 ms Beats 16.78% | 20.57 MB Beats 11.85% | 21:25 |

LC 55 note: the accumulate-based one-liner draft was wrong (it checks each index against a reach that already includes that index's own jump, so [3,2,1,0,4] passed locally); caught against the greedy reference before submitting and replaced with a reduce version with a stuck-sentinel. The submitted reduce one-liner verified against the reference on 10 named cases + 500 random arrays.
