from day51.lc617_merge_trees import TreeNode, merge_trees


def tree(val, left=None, right=None):
    return TreeNode(val, left, right)


def preorder(node, out):
    if node is None:
        out.append(None)
        return
    out.append(node.val)
    preorder(node.left, out)
    preorder(node.right, out)


def test_examples():
    a = tree(1, tree(3, tree(5)), tree(2))
    b = tree(2, tree(1, None, tree(4)), tree(3, None, tree(7)))
    merged = merge_trees(a, b)
    expected = tree(3, tree(4, tree(5), tree(4)), tree(5, None, tree(7)))
    got, want = [], []
    preorder(merged, got)
    preorder(expected, want)
    assert got == want


def test_gaps():
    assert merge_trees(None, tree(1)).val == 1
    assert merge_trees(tree(2), None).val == 2
    assert merge_trees(None, None) is None
    merged = merge_trees(tree(1, tree(2)), tree(10, None, tree(20)))
    assert merged.val == 11 and merged.left.val == 2 and merged.right.val == 20
