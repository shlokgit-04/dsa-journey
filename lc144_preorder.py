class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def n(v, l=None, r=None): return TreeNode(v, l, r)

def preorder(root):
    out, stack = [], root and [root]
    while stack:
        node = stack.pop()
        out.append(node.val)
        if node.right: stack.append(node.right)
        if node.left: stack.append(node.left)
    return out

class S:
    preorderTraversal = staticmethod(preorder)
