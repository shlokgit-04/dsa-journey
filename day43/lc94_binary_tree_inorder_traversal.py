# LC 94 Binary Tree Inorder Traversal
# Inorder = left subtree, node, right subtree. Iterative with an
# explicit stack: walk left pushing nodes, pop, record, then go right.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def inorderTraversal(self, root):
        out, stack, cur = [], [], root
        while cur or stack:
            while cur:
                stack.append(cur)
                cur = cur.left
            cur = stack.pop()
            out.append(cur.val)
            cur = cur.right
        return out
