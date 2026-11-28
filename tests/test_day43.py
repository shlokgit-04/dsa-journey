import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from day43.lc94_binary_tree_inorder_traversal import TreeNode, Solution as Inorder
from day43.lc111_minimum_depth_of_binary_tree import TreeNode as TN2, Solution as MinDepth
from day43.lc876_middle_of_the_linked_list import ListNode, Solution as Middle


def tree(*vals):
    # Level-order build the way LeetCode does: skip None children.
    if not vals or vals[0] is None:
        return None
    root = TreeNode(vals[0])
    i, queue = 1, [root]
    while queue and i < len(vals):
        node = queue.pop(0)
        if i < len(vals):
            node.left = TreeNode(vals[i]) if vals[i] is not None else None
            if node.left:
                queue.append(node.left)
            i += 1
        if i < len(vals):
            node.right = TreeNode(vals[i]) if vals[i] is not None else None
            if node.right:
                queue.append(node.right)
            i += 1
    return root


def linked(*vals):
    head = None
    for v in reversed(vals):
        head = ListNode(v, head)
    return head


def test_94_inorder():
    s = Inorder()
    assert s.inorderTraversal(None) == []
    assert s.inorderTraversal(tree(1, None, 2, 3)) == [1, 3, 2]  # LC example: [1,null,2,3] -> [1,3,2]
    assert s.inorderTraversal(tree(1)) == [1]
    t = tree(4, 2, 6, 1, 3, 5, 7)
    assert s.inorderTraversal(t) == [1, 2, 3, 4, 5, 6, 7]


def test_111_min_depth():
    s = MinDepth()
    assert s.minDepth(None) == 0
    assert s.minDepth(tree(3)) == 1
    # [2, null, 3, null, 4, null, 5, null, 6]: left-skewed chain -> 6
    node6, node5, node4, node3 = TN2(6), TN2(5), TN2(4), TN2(3)
    node2 = TN2(2)
    node3.right = node4
    node4.right = node5
    node5.right = node6
    node2.right = node3
    assert s.minDepth(node2) == 5
    # only-one-child node is not a leaf: [1, 2] -> min depth 2
    root = TN2(1)
    root.left = TN2(2)
    assert s.minDepth(root) == 2
    assert s.minDepth(tree(1, 2, 3, 4, 5)) == 2


def test_876_middle():
    s = Middle()
    assert s.middleNode(linked(1)).val == 1
    odd = linked(1, 2, 3, 4, 5)
    assert s.middleNode(odd).val == 3
    even = linked(1, 2, 3, 4, 5, 6)
    assert s.middleNode(even).val == 4
