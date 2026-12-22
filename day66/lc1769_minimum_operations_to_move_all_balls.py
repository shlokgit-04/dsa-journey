# LC 1769 Minimum Number of Operations to Move All Balls to Each Box
class Solution:
    def minOperations(self, boxes: str) -> int:
        n = len(boxes)
        ans = [0] * n
        left = left_cost = 0
        for i in range(n):
            ans[i] += left_cost
            if boxes[i] == '1':
                left += 1
            left_cost += left
        right = right_cost = 0
        for i in range(n - 1, -1, -1):
            ans[i] += right_cost
            if boxes[i] == '1':
                right += 1
            right_cost += right
        return ans
