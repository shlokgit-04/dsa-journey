"""LC 78 Subsets (backtracking; 2^n subsets)."""


def subsets(nums):
    out = []
    def backtrack(start, path):
        out.append(path[:])
        for i in range(start, len(nums)):
            backtrack(i + 1, path + [nums[i]])
    backtrack(0, [])
    return out
