"""LC 55 Jump Game."""


def can_jump(nums):
    """Greedy farthest-reachable sweep: stuck only if an index outruns reach."""
    reach = 0
    for i, n in enumerate(nums):
        if i > reach:
            return False
        reach = max(reach, i + n)
    return True
