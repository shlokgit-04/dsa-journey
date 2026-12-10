# Day 54 (Thursday, Dec 10 2026): arrays, two pointers, hashing/buckets

- LC 121 Best Time to Buy and Sell Stock: one-pass, track min price so far, best profit in O(n). Verified vs brute pair scan (1171 random cases incl. n=1 and all-decreasing).
- LC 167 Two Sum II (sorted input): two pointers converging, 1-indexed answer. Verified vs random sorted arrays (840 cases), always checks the returned pair sums to target.
- LC 347 Top K Frequent Elements: Counter + frequency buckets, fill from the highest bucket down until k. Verified property-style: k unique picks whose counts dominate every excluded element (580 random cases).
- Test-note: the day's test run caught two test-harness bugs before they could fake a pass (brute profit not floored at 0; top-k tie-break over-constrained), both fixed in the harness, solutions were right.

## LeetCode submissions (Dec 10 2026, 21:43-21:46 IST, lu_cifer) - 3/3 Accepted
- LC 121 Best Time to Buy and Sell Stock: 2214106056, Accepted 213/213, 21:43 (one-liner functools.reduce buy/sell trackers)
- LC 167 Two Sum II - Input Array Is Sorted: 2214107760, Accepted 26/26, 21:45 (one-liner bisect_left per i, 282 chars as saved, editor auto-indent 8 spaces on def)
- LC 347 Top K Frequent Elements: 2214108513, Accepted 26/26, 21:46, Runtime 2 ms Beats 98.82%, Memory 22.93 MB Beats 38.98% (one-liner Counter(nums).most_common(k), 163 chars)
Note: sign-in had dropped mid-evening and the session walled at first; a fresh browser session signed back in cleanly at 21:42 and all three were submitted then.
