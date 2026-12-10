# dsa-journey

Daily DSA practice for internship interviews. One problem a day, in Python.

Each day gets a working solution, a small test suite, and notes on the approach and complexity. Tests run with pytest: `pytest -q`.

Started October 18, 2026.
- Day 8 (Oct 23): Missing Number, Majority Element, Ransom Note - 9 tests green
- Day 9 (Oct 25): Single Number, Maximum Subarray, Merge Two Sorted Lists - 9 tests green
- Day 10 (Oct 26): Reverse String, Remove Element - 6 tests green
- Day 12 (Oct 28): Best Time to Buy and Sell Stock (LC 121) + Binary Search (LC 704) - single-pass min-price sweep, closed-interval binary search - 14 tests green
- Day 13 (Oct 29): Squares of a Sorted Array (LC 977) + Roman to Integer (LC 13), two-pointer end merge + subtraction lookahead, 6 tests green
- Day 14 (Oct 30): Longest Common Prefix (LC 14) + Linked List Cycle (LC 141) + House Robber (LC 198), horizontal scan + Floyd cycle detection + rolling take/skip DP, 9 tests green

| Day 15 | LC 217 Contains Duplicate + LC 1 Two Sum | hash set membership, one-pass complement map | [day15](day15) |
| Day 16 | LC 283 Move Zeroes + LC 20 Valid Parentheses + LC 110 Balanced Binary Tree | slow/fast partition, bracket stack, bottom-up height DFS | [day16](day16) |
| Day 17 | LC 268 Missing Number | XOR index^value accumulator | [day17](day17) |
| Day 18 | LC 242 Valid Anagram + LC 104 Max Depth + LC 88 Merge Sorted Array | Counter equality, bottom-up height DFS, back-to-front merge | [day18](day18) |
| Day 19 | LC 226 Invert BT + LC 101 Symmetric Tree + LC 70 Climbing Stairs + LC 344 Reverse String + LC 125 Valid Palindrome + LC 13 Roman to Integer | subtree swap, mirrored-pair DFS, Fibonacci DP, in-place two-pointer reverse, alnum two-pointer scan, symbol map with subtract rule | [day19](day19) |
| Day 20 | LC 206 Reverse Linked List + LC 121 Best Time to Buy and Sell Stock + LC 169 Majority Element + LC 35 Search Insert Position + LC 9 Palindrome Number | 27 |
| Day 21 | LC 27 Remove Element + LC 26 Remove Duplicates from Sorted Array + LC 350 Intersection of Two Arrays II + LC 66 Plus One + LC 189 Rotate Array | 25 |
| Day 22 | LC 202 Happy Number + LC 228 Summary Ranges + LC 387 First Unique Character in a String + LC 58 Length of Last Word + LC 191 Number of 1 Bits | 25 |
| Day 23 | LC 118 Pascal's Triangle + LC 509 Fibonacci Number + LC 155 Min Stack + LC 232 Implement Queue using Stacks + LC 404 Sum of Left Leaves | 25 |
| Day 24 | LC 122 Best Time to Buy and Sell Stock II + LC 326 Power of Three + LC 225 Implement Stack using Queues + LC 234 Palindrome Linked List + LC 347 Top K Frequent Elements | 25 |
| Day 25 | LC 387 First Unique Character in a String + LC 703 Kth Largest Element in a Stream + LC 108 Convert Sorted Array to BST | hash count two-pass scan, min-heap of size k, mid-element recursion | [day25](day25) |
| Day 26 | LC 242 Valid Anagram + LC 13 Roman to Integer + LC 14 Longest Common Prefix + LC 28 strStr + LC 198 House Robber | [notes](notes/day-26.md) |
| Day 27 | LC 121 Stock I + LC 169 Majority Element + LC 206 Reverse Linked List + LC 217 Contains Duplicate | one-pass min tracking, Boyer-Moore voting, pointer reversal, set scan |
| Day 30 | LC 20 Valid Parentheses, LC 682 Baseball Game, LC 496 Next Greater Element I, LC 739 Daily Temperatures, LC 150 Evaluate RPN | Stacks | [day30](day30/) |
| Day 29 | LC 104, 226, 543, 100, 112 | trees, DFS | 
| Day 28 | LC 344, 283, 125, 383, 412 | two pointers, hashing, string |
| Day 31 | LC 680 Valid Palindrome II, LC 443 String Compression, LC 167 Two Sum II | two pointers | [day31](day31/) |
| Day 32 | LC 205 Isomorphic Strings, LC 560 Subarray Sum Equals K, LC 525 Contiguous Array | hashing + prefix sums | [day32](day32/) |
| Day 33 | LC 15 3Sum, LC 238 Product of Array Except Self, LC 844 Backspace String Compare | two pointers + prefix products | [day33](day33/) |
| Day 34 | LC 118, 119 Pascal's Triangle(+II), LC 169 Majority Element, LC 198 House Robber, LC 746 Min Cost Climbing Stairs, LC 55 Jump Game, LC 300 LIS | DP basics + greedy + counting | [day34](day34/) |
| Day 35 | LC 11 Container With Most Water, LC 287 Find the Duplicate Number, LC 69 Sqrt(x) | two pointers + Floyd's cycle detection + binary search | [day35](day35/) |
| Day 36 | LC 49 Group Anagrams, LC 3 Longest Substring Without Repeating Characters, LC 151 Reverse Words in a String | hashing + sliding window + strings | [day36](day36/) |
| Day 37 | LC 121 Best Time to Buy and Sell Stock, LC 53 Maximum Subarray, LC 70 Climbing Stairs, LC 704 Binary Search, LC 226 Invert Binary Tree, LC 100 Same Tree | DP + Kadane + binary search + trees | [day37](day37/) |
| Day 38 | LC 344 Reverse String, LC 242 Valid Anagram, LC 125 Valid Palindrome | strings + hashing + two pointers | [day38](day38/) |
| Day 39 | LC 169 Majority Element, LC 136 Single Number, LC 268 Missing Number, LC 283 Move Zeroes, LC 27 Remove Element, LC 88 Merge Sorted Array | arrays + hashing + bit tricks | [day39](day39/) |
| Day 40 | LC 75 Sort Colors, LC 392 Is Subsequence, LC 567 Permutation in String, LC 349 Intersection of Two Arrays, LC 102 Level Order Traversal, LC 62 Unique Paths | two pointers + sliding window + hashing + trees + DP | [day40](day40/) |
| Day 41 | LC 700 Search in a BST, LC 219 Contains Duplicate II, LC 455 Assign Cookies | BST descent, last-index hash map, greedy cookie fit | [day41](day41/) |
| Day 42 | LC 977 Squares of a Sorted Array, LC 414 Third Maximum Number, LC 1207 Unique Number of Occurrences | end-pointer squares, dedupe-then-sort, count-list dedupe check | [day42](day42/) |
| Day 43 | LC 94 Binary Tree Inorder Traversal, LC 111 Minimum Depth of Binary Tree, LC 876 Middle of the Linked List | iterative stack traversal, BFS first-leaf depth, slow/fast middle | [day43](day43/) |
| Day 44 | LC 278 First Bad Version, LC 153 Find Minimum in Rotated Sorted Array, LC 290 Word Pattern, LC 389 Find the Difference, LC 152 Maximum Product Subarray | bad-boundary bisect, right-end rotated min, two-way bijection, Counter subtraction, running max/min swap | [day44](day44/) |
| Day 45 | LC 121 Best Time to Buy and Sell Stock, LC 283 Move Zeroes, LC 746 Min Cost Climbing Stairs | running-min profit scan, in-place nonzero compaction, rolling two-step stair DP | [day45](day45/) |

| Day 46 | LC 205 Isomorphic Strings + LC 572 Subtree of Another Tree + LC 724 Find Pivot Index + LC 3 Longest Substring Without Repeating Characters + LC 338 Counting Bits | two-way char maps, recursive subtree equality, running prefix vs total, last-seen sliding window, i>>1 bit-count DP | [day46](day46) |
| Day 47 | LC 200 Number of Islands + LC 56 Merge Intervals + LC 139 Word Break | grid flood fill DFS, sort-then-merge sweep, prefix reachability DP | [day47](day47) |
| Day 48 | LC 34 Find First and Last Position + LC 74 Search a 2D Matrix + LC 680 Valid Palindrome II | biased binary search on both ends, flattened r*c index search, two-pointer with one free deletion | [day48](day48) |
| Day 49 | LC 392 Is Subsequence + LC 11 Container With Most Water + LC 287 Find the Duplicate Number | greedy in-order subsequence match, move-the-shorter-wall two pointers, binary search on value count | [day49](day49) |
| Day 50 | LC 560 Subarray Sum Equals K + LC 94 Binary Tree Inorder Traversal + LC 198 House Robber | prefix-sum hashmap count, recursive left-node-right concat, rolling take/skip DP | [day50](day50) |
| Day 51 | LC 48 Rotate Image + LC 448 Disappeared Numbers + LC 5 Longest Palindromic Substring + LC 617 Merge Two Binary Trees + LC 55 Jump Game | transpose-then-reverse rotation, mark-by-negation, expand around center, dual-tree sum walk, greedy farthest reach | [day51](day51) |
| Day 52 | LC 896 Monotonic Array + LC 383 Ransom Note + LC 91 Decode Ways | dual-pass monotonicity, counter subtraction, rolling two-var decode DP | [day52](day52) |
| Day 53 | LC 33 Search in Rotated Sorted Array + LC 78 Subsets + LC 322 Coin Change | rotated-array binary search, subset backtracking, bottom-up coin DP | [day53](day53) |
- Day 54 (Thu Dec 10 2026): LC 121 stock, LC 167 two sum II, LC 347 top k frequent (arrays, two pointers, buckets)
