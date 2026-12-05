# Day 50

## LC 560 Subarray Sum Equals K
Prefix-sum + hashmap: a running sum S has a subarray summing to k ending here
exactly when an earlier prefix equals S - k, so count prefix sums as you walk
the array (map starts with {0: 1}). O(n) time, O(n) space; 93/93 accepted.

## LC 94 Binary Tree Inorder Traversal
Left, node, right order. Recursive one-pass: empty tree is [], otherwise
traverse the left subtree, append this node's value, traverse the right
subtree and concatenate. 71/71 accepted, 0 ms.

## LC 198 House Robber
Take/skip DP folded into one accumulator pair (prev, curr): each house either
keeps curr or adds its loot to prev, i.e. curr' = max(curr, prev + n).
Non-adjacent optimum falls out of the recurrence. 70/70 accepted.
