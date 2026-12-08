"""LC 896 Monotonic Array."""

def is_monotonic(nums):
    inc = all(a <= b for a, b in zip(nums, nums[1:]))
    return inc or all(a >= b for a, b in zip(nums, nums[1:]))
