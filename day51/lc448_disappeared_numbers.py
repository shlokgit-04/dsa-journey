"""LC 448 Find All Numbers Disappeared in an Array."""


def find_disappeared_numbers(nums):
    """Mark each seen value by negating the entry at index value-1.

    Whatever index survives with a positive value is a number 1..n that
    never appeared. O(n) time, O(1) extra space (output aside).
    """
    for n in nums:
        idx = abs(n) - 1
        if nums[idx] > 0:
            nums[idx] = -nums[idx]
    return [i + 1 for i, v in enumerate(nums) if v > 0]
