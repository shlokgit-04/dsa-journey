from lc144_preorder import TreeNode, n

def postorder(root):
    out, stack = [], root and [root]
    while stack:
        node = stack.pop()
        out.append(node.val)
        if node.left: stack.append(node.left)
        if node.right: stack.append(node.right)
    return out[::-1]

class S:
    postorderTraversal = staticmethod(postorder)
