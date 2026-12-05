# LeetCode 2786: Visit Array Positions to Maximize Score

**LeetCode Problem #2786 — Visit Array Positions to Maximize Score**
Solve LeetCode Visit Array Positions to Maximize Score using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Visit Array Positions to Maximize Score |
| LeetCode | #2786 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a **0-indexed** integer array `nums` and a positive integer `x`.

You are **initially** at position `0` in the array and you can visit other positions according to the following rules:

If you are currently in position `i`, then you can move to **any** position `j` such that `i < j`. 
 For each position `i` that you visit, you get a score of `nums[i]`. 
 If you move from a position `i` to a position `j` and the **parities** of `nums[i]` and `nums[j]` differ, then you lose a score of `x`.

Return *the **maximum** total score you can get*.

**Note** that initially you have `nums[0]` points.

## Constraints
- `2 <= nums.length <= 10^5`
- `1 <= nums[i], x <= 10^6`

## Examples
### Example 1
- **Input:** `nums = [2,3,6,1,9,2], x = 5`
- **Output:** `13`
- **Explanation:** We can visit the following positions in the array: 0 -> 2 -> 3 -> 4.
The corresponding values are 2, 6, 1 and 9. Since the integers 6 and 1 have different parities, the move 2 -> 3 will make you lose a score of x = 5.
The total score will be: 2 + 6 + 1 + 9 - 5 = 13.

### Example 2
- **Input:** `nums = [2,4,6,8], x = 3`
- **Output:** `20`
- **Explanation:** All the integers in the array have the same parities, so we can visit all of them without losing any score.
The total score is: 2 + 4 + 6 + 8 = 20.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Visit Array Positions to Maximize Score**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [2,3,6,1,9,2], x = 5`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `13`.
4. **Verification:** We can visit the following positions in the array: 0 -> 2 -> 3 -> 4.
The corresponding values are 2, 6, 1 and 9. Since the integers 6 and 1 have different parities, the move 2 -> 3 will make you lose a score of x = 5.
The total score will be: 2 + 6 + 1 + 9 - 5 = 13.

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
from typing import List

class Solution:
    def maxScore(self, nums: List[int], x: int) -> int:
        NEG = float('-inf')
        best = [NEG, NEG]
        best[nums[0] % 2] = nums[0]
        for v in nums[1:]:
            p = v % 2
            cur = v + max(best[p], best[1 - p] - x)
            if cur > best[p]:
                best[p] = cur
        return max(best)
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
- [2587. Rearrange Array to Maximize Prefix Score](../../2501-3000/2587-rearrange-array-to-maximize-prefix-score/)
- [1799. Maximize Score After N Operations](../../1501-2000/1799-maximize-score-after-n-operations/)
- [2155. All Divisions With the Highest Score of a Binary Array](../../2001-2500/2155-all-divisions-with-the-highest-score-of-a-binary-array/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/visit-array-positions-to-maximize-score/)
