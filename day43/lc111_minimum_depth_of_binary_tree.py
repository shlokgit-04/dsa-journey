# LC 111 Minimum Depth of Binary Tree
# Depth of the SHORTEST root-to-leaf path. A leaf is a node with no
# children, so a node with only one child does not count as a leaf.
# BFS level by level: the first leaf reached is the minimum depth.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def minDepth(self, root):
        if not root:
            return 0
        level, frontier = 1, [root]
        while frontier:
            nxt = []
            for node in frontier:
                if not node.left and not node.right:
                    return level
                for child in (node.left, node.right):
                    if child:
                        nxt.append(child)
            frontier = nxt
            level += 1
        return level
