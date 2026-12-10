# Day 54 (Thursday, Dec 10 2026): arrays, two pointers, hashing/buckets

- LC 121 Best Time to Buy and Sell Stock: one-pass, track min price so far, best profit in O(n). Verified vs brute pair scan (1171 random cases incl. n=1 and all-decreasing).
- LC 167 Two Sum II (sorted input): two pointers converging, 1-indexed answer. Verified vs random sorted arrays (840 cases), always checks the returned pair sums to target.
- LC 347 Top K Frequent Elements: Counter + frequency buckets, fill from the highest bucket down until k. Verified property-style: k unique picks whose counts dominate every excluded element (580 random cases).
- Test-note: the day's test run caught two test-harness bugs before they could fake a pass (brute profit not floored at 0; top-k tie-break over-constrained), both fixed in the harness, solutions were right.
