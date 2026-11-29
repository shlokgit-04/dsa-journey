# Day 44 (Sun Nov 29, 2026)

| Problem | File | Idea |
| --- | --- | --- |
| LC 278 First Bad Version | [lc278_first_bad_version.py](lc278_first_bad_version.py) | Binary search the monotone bad boundary, hi = mid |
| LC 153 Find Minimum in Rotated Sorted Array | [lc153_find_minimum_in_rotated_sorted_array.py](lc153_find_minimum_in_rotated_sorted_array.py) | Compare mid against the right end, hi = mid keeps the min |
| LC 290 Word Pattern | [lc290_word_pattern.py](lc290_word_pattern.py) | Two-way bijection via setdefault both directions |
| LC 389 Find the Difference | [lc389_find_the_difference.py](lc389_find_the_difference.py) | Counter subtraction leaves the one extra char |
| LC 152 Maximum Product Subarray | [lc152_maximum_product_subarray.py](lc152_maximum_product_subarray.py) | Running max AND min, swap on negatives |

Tests: `pytest tests/test_day44.py -q` — 5 tests, 30 assertions green.
Notes: [notes/day-44.md](../notes/day-44.md)
