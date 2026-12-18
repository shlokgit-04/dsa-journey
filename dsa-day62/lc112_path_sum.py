class Solution:
    def hasPathSum(self, root, targetSum): return bool(root) and (targetSum == root.val and not root.left and not root.right or (self.hasPathSum(root.left, targetSum - root.val) if root.left else False) or (self.hasPathSum(root.right, targetSum - root.val) if root.right else False))
