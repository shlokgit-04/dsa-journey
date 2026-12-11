"""LC 53 Maximum Subarray - Kadane's, reduce carrying (best, cur)."""


def max_subarray(nums):
    import functools
    return functools.reduce(
        lambda a, x: (max(a[0], max(x, a[1] + x)), max(x, a[1] + x)),
        nums[1:],
        (nums[0], nums[0]),
    )[0]
