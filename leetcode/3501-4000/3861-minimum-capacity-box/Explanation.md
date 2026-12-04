# LeetCode 3861: Minimum Capacity Box

**LeetCode Problem #3861 — Minimum Capacity Box**
Solve LeetCode Minimum Capacity Box using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Capacity Box |
| LeetCode | #3861 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `capacity`, where `capacity[i]` represents the capacity of the `i^th` box, and an integer `itemSize` representing the size of an item.

The `i^th` box can store the item if `capacity[i] >= itemSize`.

Return an integer denoting the index of the box with the **minimum** capacity that can store the item. If multiple such boxes exist, return the **smallest index**.

If no box can store the item, return -1.

## Constraints
- `1 <= capacity.length <= 100`
- `1 <= capacity[i] <= 100`
- `1 <= itemSize <= 100`

## Examples
### Example 1
- **Input:** `capacity = [1,5,3,7], itemSize = 3`
- **Output:** `2`
- **Explanation:** The box at index 2 has a capacity of 3, which is the minimum capacity that can store the item. Thus, the answer is 2.

### Example 2
- **Input:** `capacity = [3,5,4,3], itemSize = 2`
- **Output:** `0`
- **Explanation:** The minimum capacity that can store the item is 3, and it appears at indices 0 and 3. Thus, the answer is 0.

### Example 3
- **Input:** `capacity = [4], itemSize = 5`
- **Output:** `-1`
- **Explanation:** No box has enough capacity to store the item, so the answer is -1.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Minimum Capacity Box**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `capacity = [1,5,3,7], itemSize = 3`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `2`.
4. **Verification:** The box at index 2 has a capacity of 3, which is the minimum capacity that can store the item. Thus, the answer is 2.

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
    def minimumIndex(self, capacity, itemSize):
        best = -1
        for i, c in enumerate(capacity):
            if c >= itemSize and (best == -1 or c < capacity[best]):
                best = i
        return best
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
- [1263. Minimum Moves to Move a Box to Their Target Location](../../1001-1500/1263-minimum-moves-to-move-a-box-to-their-target-location/)
- [1769. Minimum Number of Operations to Move All Balls to Each Box](../../1501-2000/1769-minimum-number-of-operations-to-move-all-balls-to-each-box/)
- [1011. Capacity To Ship Packages Within D Days](../../1001-1500/1011-capacity-to-ship-packages-within-d-days/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-capacity-box/)
