# LC 198. House Robber
# Two rolling values: best if we skip this house vs rob it.
# best_here = max(best_skip_prev + money, best_rob_prev). O(n), O(1).


def rob(nums):
    skip, take = 0, 0
    for money in nums:
        skip, take = max(skip, take), skip + money
    return max(skip, take)
