"""LC 70 Climbing Stairs (Easy) — day 57, DP (Fibonacci).

f(n) = f(n-1) + f(n-2), two rolling variables, O(1) space.
One-liner form (submitted): functools.reduce over (a, b) pairs.
"""


def climb_stairs(n: int) -> int:
    a, b = 1, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b
