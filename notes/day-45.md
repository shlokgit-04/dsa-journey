# Day 45 (Mon Nov 30, 2026)

Set: LC 121 Best Time to Buy and Sell Stock, LC 283 Move Zeroes, LC 746 Min Cost Climbing Stairs.

## LC 121 Best Time to Buy and Sell Stock
One pass with a running minimum: the best profit selling on day i is price[i] minus the cheapest price seen before it. Track low and best together; a falling day can only lower the min, so the best profit never dips below 0 on a monotone decline (the "no transaction" case falls out for free).

## LC 283 Move Zeroes
Two writes, no extra list: copy every nonzero element forward into the next free slot (the write index moves only on nonzeros), then fill the tail with zeroes. The nonzero order is preserved because the scan never reorders, it only compacts.

## LC 746 Min Cost Climbing Stairs
Reach cost for a step is its own cost plus the cheaper of the two previous steps, because the last hop is 1 or 2. A rolling (dp[i-2], dp[i-1]) pair keeps it O(1) space, and the answer is the cheaper of the final two steps since one free hop from either reaches the top.

## Takeaways
- "Best difference so far" problems collapse to a running min plus one comparison.
- In-place compaction beats two lists: write pointer over a read pointer, tail filled after.
- Stair-step DP only ever needs the last two states, so the array is a pair.
