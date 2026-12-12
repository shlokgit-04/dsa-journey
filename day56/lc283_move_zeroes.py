"""LC 283 Move Zeroes (two pointers, Day 56, Sat Dec 12 2026)."""
def move_zeroes(nums: list) -> None:
    ins = 0
    for x in nums:
        if x: nums[ins] = x; ins += 1
    nums[ins:] = [0] * (len(nums) - ins)
