# LC 572 Subtree of Another Tree
# For every node of the big tree ask "is this exactly subRoot?".
# sameTree is the classic two-tree equality: same value, same nulls,
# recurse left and right. The subtree check short-circuits on a match
# and otherwise keeps walking down, trying each node as a root.


class Solution:
    def isSubtree(self, root, subRoot):
        if root is None:
            return subRoot is None
        if self._same(root, subRoot):
            return True
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

    def _same(self, a, b):
        if a is None or b is None:
            return a is b
        return a.val == b.val and self._same(a.left, b.left) and self._same(a.right, b.right)
