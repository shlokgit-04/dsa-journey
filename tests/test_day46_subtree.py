import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from day46.lc572_subtree_of_another_tree import Solution


class TreeNode:
    def __init__(self, val=0):
        self.val = val
        self.left = None
        self.right = None


def tree(*vals):
    nodes = [None if v is None else TreeNode(v) for v in vals]
    for i, n in enumerate(nodes):
        if n is None:
            continue
        l, r = 2 * i + 1, 2 * i + 2
        if l < len(nodes) and nodes[l] is not None:
            n.left = nodes[l]
        if r < len(nodes) and nodes[r] is not None:
            n.right = nodes[r]
    return nodes[0]


def test_572_subtree():
    sol = Solution()
    assert sol.isSubtree(tree(3, 4, 5, 1, 2), tree(4, 1, 2)) is True
    assert sol.isSubtree(tree(3, 4, 5, 1, 2, None, None, None, None, 0), tree(4, 1, 2)) is False
    assert sol.isSubtree(tree(1, 1), tree(1)) is True
    assert sol.isSubtree(tree(1), tree(1)) is True
    assert sol.isSubtree(tree(1, 2, 3), tree(2, 3)) is False
