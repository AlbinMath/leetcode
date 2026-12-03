# LeetCode 3668: Restore Finishing Order

**LeetCode Problem #3668 — Restore Finishing Order**
Solve LeetCode Restore Finishing Order using Python and Tree & Graph. This solution finds the optimal result using Depth-First Search (DFS) / Breadth-First Search (BFS) in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Restore Finishing Order |
| LeetCode | #3668 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | Depth-First Search (DFS) / Breadth-First Search (BFS) |
| Data Structure | Tree / Graph / Grid |
| Pattern | Tree & Graph |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an integer array `order` of length `n` and an integer array `friends`.

`order` contains every integer from 1 to `n` **exactly once**, representing the IDs of the participants of a race in their **finishing** order. 
 `friends` contains the IDs of your friends in the race **sorted** in strictly increasing order. Each ID in friends is guaranteed to appear in the `order` array.

Return an array containing your friends' IDs in their **finishing** order.

## Constraints
- `1 <= n == order.length <= 100`
- `order` contains every integer from 1 to `n` exactly once
- `1 <= friends.length <= min(8, n)`
- `1 <= friends[i] <= n`
- `friends` is strictly increasing

## Examples
### Example 1
- **Input:** `order = [3,1,2,5,4], friends = [1,3,4]`
- **Output:** `[3,1,4]`
- **Explanation:** The finishing order is [

### Example 2
- **Input:** `order = [1,4,5,3,2], friends = [2,5]`
- **Output:** `[5,2]`
- **Explanation:** The finishing order is [1, 4,

## Key Insight
Leverage **Tree & Graph** with **Tree / Graph / Grid** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Restore Finishing Order**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `order = [3,1,2,5,4], friends = [1,3,4]`.
2. **Processing Steps:** We apply **Depth-First Search (DFS) / Breadth-First Search (BFS)** using our **Tree / Graph / Grid**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `[3,1,4]`.
4. **Verification:** The finishing order is [

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(n) — Memory footprint corresponds to auxiliary storage for Tree / Graph / Grid.

## Pattern
**Tree & Graph**

## Topics
- Tree
- Graph
- DFS
- BFS

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
class Solution:
    def recoverOrder(self, order, friends):
        fs = set(friends)
        return [x for x in order if x in fs]
```

## Why This Works
By utilizing **Tree & Graph**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [102. Binary Tree Level Order Traversal](../../0001-0500/0102-binary-tree-level-order-traversal/)
- [103. Binary Tree Zigzag Level Order Traversal](../../0001-0500/0103-binary-tree-zigzag-level-order-traversal/)
- [107. Binary Tree Level Order Traversal II](../../0001-0500/0107-binary-tree-level-order-traversal-ii/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/restore-finishing-order/)
