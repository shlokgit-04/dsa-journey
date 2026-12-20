# LC 104. Maximum Depth of Binary Tree (Easy) - fresh solve
# Verdict (read on the submission page): Accepted 40/40
# Submission 2219263172 - Dec 17 2026 21:23 IST - lu_cifer
# https://leetcode.com/problems/maximum-depth-of-binary-tree/submissions/2219263172/
class Solution: maxDepth = lambda self, root: 0 if not root else 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
