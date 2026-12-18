class Solution:
    def sortedArrayToBST(self, nums): return (lambda f: f(f, 0, len(nums) - 1))(lambda f, l, r: None if l > r else (m := (l + r) // 2, TreeNode(nums[m], f(f, l, m - 1), f(f, m + 1, r)))[1])
