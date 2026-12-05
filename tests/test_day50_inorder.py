from day50.lc94_inorder_traversal import TreeNode, inorder_traversal


def test_empty():
    assert inorder_traversal(None) == []


def test_single():
    assert inorder_traversal(TreeNode(1)) == [1]


def test_left_skew():
    r = TreeNode(4, TreeNode(3, TreeNode(2, TreeNode(1))))
    assert inorder_traversal(r) == [1, 2, 3, 4]


def test_mixed():
    r = TreeNode(2, TreeNode(3, TreeNode(6), TreeNode(7)),
                 TreeNode(4, right=TreeNode(5, TreeNode(8))))
    assert inorder_traversal(r) == [6, 3, 7, 2, 4, 8, 5]
