# LeetCode 3592: Inverse Coin Change

**LeetCode Problem #3592 — Inverse Coin Change**
Solve LeetCode Inverse Coin Change using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Inverse Coin Change |
| LeetCode | #3592 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a **1-indexed** integer array `numWays`, where `numWays[i]` represents the number of ways to select a total amount `i` using an **infinite** supply of some *fixed* coin denominations. Each denomination is a **positive** integer with value **at most** `numWays.length`.

However, the exact coin denominations have been *lost*. Your task is to recover the set of denominations that could have resulted in the given `numWays` array.

Return a **sorted** array containing **unique** integers which represents this set of denominations.

If no such set exists, return an **empty** array.

## Constraints
- `1 <= numWays.length <= 100`
- `0 <= numWays[i] <= 2 * 10^8`

## Examples
### Example 1
- **Input:** `numWays = [0,1,0,2,0,3,0,4,0,5]`
- **Output:** `[2,4,6]`
- **Explanation:** Amount 
 Number of ways 
 Explanation 
 
 
 1 
 0 
 There is no way to select coins with total value 1. 
 
 
 2 
 1 
 The only way is `[2]`. 
 
 
 3 
 0 
 There is no way to select coins with total value 3. 
 
 
 4 
 2 
 The ways are `[2, 2]` and `[4]`. 
 
 
 5 
 0 
 There is no way to select coins with total value 5. 
 
 
 6 
 3 
 The ways are `[2, 2, 2]`, `[2, 4]`, and `[6]`. 
 
 
 7 
 0 
 There is no way to select coins with total value 7. 
 
 
 8 
 4 
 The ways are `[2, 2, 2, 2]`, `[2, 2, 4]`, `[2, 6]`, and `[4, 4]`. 
 
 
 9 
 0 
 There is no way to select coins with total value 9. 
 
 
 10 
 5 
 The ways are `[2, 2, 2, 2, 2]`, `[2, 2, 2, 4]`, `[2, 4, 4]`, `[2, 2, 6]`, and `[4, 6]`.

### Example 2
- **Input:** `numWays = [1,2,2,3,4]`
- **Output:** `[1,2,5]`
- **Explanation:** Amount 
 Number of ways 
 Explanation 
 
 
 1 
 1 
 The only way is `[1]`. 
 
 
 2 
 2 
 The ways are `[1, 1]` and `[2]`. 
 
 
 3 
 2 
 The ways are `[1, 1, 1]` and `[1, 2]`. 
 
 
 4 
 3 
 The ways are `[1, 1, 1, 1]`, `[1, 1, 2]`, and `[2, 2]`. 
 
 
 5 
 4 
 The ways are `[1, 1, 1, 1, 1]`, `[1, 1, 1, 2]`, `[1, 2, 2]`, and `[5]`.

### Example 3
- **Input:** `numWays = [1,2,3,4,15]`
- **Output:** `[]`
- **Explanation:** No set of denomination satisfies this array.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Inverse Coin Change**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `numWays = [0,1,0,2,0,3,0,4,0,5]`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `[2,4,6]`.
4. **Verification:** Amount 
 Number of ways 
 Explanation 
 
 
 1 
 0 
 There is no way to select coins with total value 1. 
 
 
 2 
 1 
 The only way is `[2]`. 
 
 
 3 
 0 
 There is no way to select coins with total value 3. 
 
 
 4 
 2 
 The ways are `[2, 2]` and `[4]`. 
 
 
 5 
 0 
 There is no way to select coins with total value 5. 
 
 
 6 
 3 
 The ways are `[2, 2, 2]`, `[2, 4]`, and `[6]`. 
 
 
 7 
 0 
 There is no way to select coins with total value 7. 
 
 
 8 
 4 
 The ways are `[2, 2, 2, 2]`, `[2, 2, 4]`, `[2, 6]`, and `[4, 4]`. 
 
 
 9 
 0 
 There is no way to select coins with total value 9. 
 
 
 10 
 5 
 The ways are `[2, 2, 2, 2, 2]`, `[2, 2, 2, 4]`, `[2, 4, 4]`, `[2, 2, 6]`, and `[4, 6]`.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Array.

## Pattern
**Array / General**

## Topics
- Array

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
class Solution:
    def findCoins(self, numWays):
        n = len(numWays)
        ways = [0] * (n + 1)
        ways[0] = 1
        coins = []
        for i in range(1, n + 1):
            diff = numWays[i - 1] - ways[i]
            if diff == 0:
                continue
            if diff != 1:
                return []
            coins.append(i)
            for j in range(i, n + 1):
                ways[j] += ways[j - i]
        return coins
```

## Why This Works
By utilizing **Array / General**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [322. Coin Change](../../0001-0500/0322-coin-change/)
- [518. Coin Change II](../../0501-1000/0518-coin-change-ii/)
- [3222. Find the Winning Player in Coin Game](../../3001-3500/3222-find-the-winning-player-in-coin-game/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/inverse-coin-change/)
