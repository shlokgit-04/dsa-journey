# Day 47

Three problems: grid DFS, interval merging, string DP.

## LC 200 Number of Islands
Flood fill. Walk the grid; every "1" you meet is a new island, so count it and
sink the whole component to "0" with DFS in four directions before moving on.
Each cell is visited once, O(m*n) time, O(m*n) worst-case stack for a
snake-shaped island. The grid is mutated in place, so tests pass a fresh copy.

## LC 56 Merge Intervals
Sort by start, then sweep. If the current interval starts at or before the
last merged end, they overlap: extend the last end with max(ends). Touching
intervals ([1,4] and [4,5]) merge because the check is <=. O(n log n) for the
sort, everything else linear.

## LC 139 Word Break
Reachability DP over prefixes. reachable[i] is true when s[:i] can be built
from dictionary words; check every split j < i where reachable[j] holds and
s[j:i] is a word. Empty string is trivially reachable, which is why the empty
case returns True. O(n^2) substring checks with set lookup.

## Takeaways
- Flood fill and interval sweeps are the same idea: touch each element once,
  grow the region you already own.
- In DP, seeding the base case (empty prefix reachable) is what makes the
  recurrence close over the whole string.
