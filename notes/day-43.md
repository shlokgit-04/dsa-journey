# Day 43 (Sat Nov 28, 2026)

Set: LC 94 Binary Tree Inorder Traversal, LC 111 Minimum Depth of Binary Tree, LC 876 Middle of the Linked List.

## LC 94 Binary Tree Inorder Traversal
Left, node, right. Iterative: walk left pushing nodes, pop, record, go right. Classic stack pattern to know cold for the recursive-free version.
Pitfall hit while testing: a compact-array tree builder that maps children by index (2i+1 / 2i+2) does NOT match LeetCode level order, which skips null children. Rebuilt the helper with a queue. LC example [1,null,2,3] actually has 2's left = 3, so the inorder is [1,3,2] (first draft expected [1,2,3] and failed).

## LC 111 Minimum Depth of Binary Tree
The trap: the minimum depth ends at a LEAF (no children at all). A node with only one child is not a leaf, so its subtree must be descended. BFS level by level; the first leaf reached gives the minimum. Greedy "shortest branch" fails on skewed trees: for the [2,null,3,null,4,null,5,null,6]-style right chain the answer is the full chain depth.

## LC 876 Middle of the Linked List
Slow/fast pointers. Fast does two steps per slow's one; when fast runs off the end, slow sits on the middle. Even length lands on the SECOND middle, which is what the problem asks for (return the later node).

## Takeaways
- Stack-based traversal vs queue-based BFS: 94 uses a stack of pending ancestors, 111 uses a queue of whole levels.
- "Depth" questions hinge on the definition of leaf; re-read it before writing.
- Level-order builders must skip nulls with a queue, not fixed index math.
