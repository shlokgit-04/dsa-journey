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
