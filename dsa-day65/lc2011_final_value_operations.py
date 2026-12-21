# 2011. Final Value of Variable After Performing Operations - Accepted 259/259, 0 ms beats 100.00%
class Solution:
    def finalValueAfterOperations(self, operations: list[str]) -> int:
        return sum(1 if op[1] == '+' else -1 for op in operations)
