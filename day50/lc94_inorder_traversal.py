# LC 94. Binary Tree Inorder Traversal
# Iterative with an explicit stack: walk left, pop, visit, go right.
# Avoids recursion depth limits on skewed trees.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def inorder_traversal(root):
    out, stack, node = [], [], root
    while node or stack:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        out.append(node.val)
        node = node.right
    return out
