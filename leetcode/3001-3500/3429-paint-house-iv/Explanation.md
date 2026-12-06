# LeetCode 3429: Paint House IV

**LeetCode Problem #3429 — Paint House IV**
Solve LeetCode Paint House IV using Python and Hash Map. This solution finds the optimal result using Complement Lookup / Hash Table Frequency in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Paint House IV |
| LeetCode | #3429 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | Complement Lookup / Hash Table Frequency |
| Data Structure | Dictionary / Hash Map |
| Pattern | Hash Map |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an **even** integer `n` representing the number of houses arranged in a straight line, and a 2D array `cost` of size `n x 3`, where `cost[i][j]` represents the cost of painting house `i` with color `j + 1`.

The houses will look **beautiful** if they satisfy the following conditions:

No **two** adjacent houses are painted the same color. 
 Houses **equidistant** from the ends of the row are **not** painted the same color. For example, if `n = 6`, houses at positions `(0, 5)`, `(1, 4)`, and `(2, 3)` are considered equidistant.

Return the **minimum** cost to paint the houses such that they look **beautiful**.

## Constraints
- `2 <= n <= 10^5`
- `n` is even.
- `cost.length == n`
- `cost[i].length == 3`
- `0 <= cost[i][j] <= 10^5`

## Examples
### Example 1
- **Input:** `n = 4, cost = [[3,5,7],[6,2,9],[4,8,1],[7,3,5]]`
- **Output:** `9`
- **Explanation:** The optimal painting sequence is `[1, 2, 3, 2]` with corresponding costs `[3, 2, 1, 3]`. This satisfies the following conditions: 

 
 No adjacent houses have the same color. 
 Houses at positions 0 and 3 (equidistant from the ends) are not painted the same color `(1 != 2)`. 
 Houses at positions 1 and 2 (equidistant from the ends) are not painted the same color `(2 != 3)`. 
 

 The minimum cost to paint the houses so that they look beautiful is `3 + 2 + 1 + 3 = 9`.

### Example 2
- **Input:** `n = 6, cost = [[2,4,6],[5,3,8],[7,1,9],[4,6,2],[3,5,7],[8,2,4]]`
- **Output:** `18`
- **Explanation:** The optimal painting sequence is `[1, 3, 2, 3, 1, 2]` with corresponding costs `[2, 8, 1, 2, 3, 2]`. This satisfies the following conditions: 

 
 No adjacent houses have the same color. 
 Houses at positions 0 and 5 (equidistant from the ends) are not painted the same color `(1 != 2)`. 
 Houses at positions 1 and 4 (equidistant from the ends) are not painted the same color `(3 != 1)`. 
 Houses at positions 2 and 3 (equidistant from the ends) are not painted the same color `(2 != 3)`. 
 

 The minimum cost to paint the houses so that they look beautiful is `2 + 8 + 1 + 2 + 3 + 2 = 18`.

## Key Insight
Store previously seen elements or their frequencies in a hash map to achieve instant $O(1)$ lookup rather than nested $O(n^2)$ iterations.

## Approach
To solve **Paint House IV**, we observe the problem requirements and utilize the **Array / General** technique. By maintaining a **Array**, we can store elements and their corresponding indices or frequencies. This allows us to look up complements or past values in $O(1)$ time instead of scanning through nested iterations.

## Algorithm
1. Initialize a **Array** to record observed values and indices.
2. Iterate through elements, querying the hash map for complementary conditions.
3. Insert the current element into the hash map if no match is found.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 4, cost = [[3,5,7],[6,2,9],[4,8,1],[7,3,5]]`.
2. **Processing Steps:** We apply **Complement Lookup / Hash Table Frequency** using our **Dictionary / Hash Map**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `9`.
4. **Verification:** The optimal painting sequence is `[1, 2, 3, 2]` with corresponding costs `[3, 2, 1, 3]`. This satisfies the following conditions: 

 
 No adjacent houses have the same color. 
 Houses at positions 0 and 3 (equidistant from the ends) are not painted the same color `(1 != 2)`. 
 Houses at positions 1 and 2 (equidistant from the ends) are not painted the same color `(2 != 3)`. 
 

 The minimum cost to paint the houses so that they look beautiful is `3 + 2 + 1 + 3 = 9`.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(n) — Memory footprint corresponds to auxiliary storage for Dictionary / Hash Map.

## Pattern
**Hash Map**

## Topics
- Hash Table
- Array
- Complement Lookup

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
class Solution:
    def minCost(self, n: int, cost: List[List[int]]) -> int:
        pairs = [(a, b) for a in range(3) for b in range(3) if a != b]
        dp = {(a, b): cost[0][a] + cost[n - 1][b] for a, b in pairs}
        for i in range(1, n // 2):
            new = {}
            for c, d in pairs:
                best = min(v for (a, b), v in dp.items() if a != c and b != d)
                new[(c, d)] = best + cost[i][c] + cost[n - 1 - i][d]
            dp = new
        return min(dp.values())
```

## Why This Works
By utilizing **Hash Map**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Using the same element twice.
2. Checking the map before inserting elements in the correct order.
3. Inefficient hash functions or unnecessary duplicate key updates.

## Interview Notes
- **Tests:** Hash map usage, complement/frequency lookup, and $O(n)$ time optimization.
- **Follow-up:** Can you solve the problem in $O(1)$ extra space if the input array is sorted?

## Related Problems
- [1473. Paint House III](../../1001-1500/1473-paint-house-iii/)
- [1411. Number of Ways to Paint N × 3 Grid](../../1001-1500/1411-number-of-ways-to-paint-n-3-grid/)
- [198. House Robber](../../0001-0500/0198-house-robber/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/paint-house-iv/)
