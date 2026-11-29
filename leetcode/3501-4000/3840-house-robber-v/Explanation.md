# LeetCode 3840: House Robber V

**LeetCode Problem #3840 — House Robber V**
Solve LeetCode House Robber V using Python and Tree & Graph. This solution finds the optimal result using Depth-First Search (DFS) / Breadth-First Search (BFS) in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | House Robber V |
| LeetCode | #3840 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | Depth-First Search (DFS) / Breadth-First Search (BFS) |
| Data Structure | Tree / Graph / Grid |
| Pattern | Tree & Graph |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are a professional robber planning to rob houses along a street. Each house has a certain amount of money stashed and is protected by a security system with a color code.

You are given two integer arrays `nums` and `colors`, both of length `n`, where `nums[i]` is the amount of money in the `i^th` house and `colors[i]` is the color code of that house.

You **cannot rob two adjacent** houses if they share the **same color** code.

Return the **maximum** amount of money you can rob.

## Constraints
- `1 <= n == nums.length == colors.length <= 10^5`
- `1 <= nums[i], colors[i] <= 10^5`

## Examples
### Example 1
- **Input:** `nums = [1,4,3,5], colors = [1,1,2,2]`
- **Output:** `9`
- **Explanation:** Choose houses `i = 1` with `nums[1] = 4` and `i = 3` with `nums[3] = 5` because they are non-adjacent. 
 Thus, the total amount robbed is `4 + 5 = 9`.

### Example 2
- **Input:** `nums = [3,1,2,4], colors = [2,3,2,2]`
- **Output:** `8`
- **Explanation:** Choose houses `i = 0` with `nums[0] = 3`, `i = 1` with `nums[1] = 1`, and `i = 3` with `nums[3] = 4`. 
 This selection is valid because houses `i = 0` and `i = 1` have different colors, and house `i = 3` is non-adjacent to `i = 1`. 
 Thus, the total amount robbed is `3 + 1 + 4 = 8`.

### Example 3
- **Input:** `nums = [10,1,3,9], colors = [1,1,1,2]`
- **Output:** `22`
- **Explanation:** Choose houses `i = 0` with `nums[0] = 10`, `i = 2` with `nums[2] = 3`, and `i = 3` with `nums[3] = 9`. 
 This selection is valid because houses `i = 0` and `i = 2` are non-adjacent, and houses `i = 2` and `i = 3` have different colors. 
 Thus, the total amount robbed is `10 + 3 + 9 = 22`.

## Key Insight
Leverage **Tree & Graph** with **Tree / Graph / Grid** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **House Robber V**, we observe the problem requirements and utilize the **Tree & Graph** technique. We conduct a structured Breadth-First Search (BFS) or Depth-First Search (DFS) traversal, tracking visited nodes to process connections without cycles.

## Algorithm
1. Initialize queue/stack with initial node.
2. Pop current node, visit adjacent neighbors, and push valid unvisited nodes.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,4,3,5], colors = [1,1,2,2]`.
2. **Processing Steps:** We apply **Depth-First Search (DFS) / Breadth-First Search (BFS)** using our **Tree / Graph / Grid**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `9`.
4. **Verification:** Choose houses `i = 1` with `nums[1] = 4` and `i = 3` with `nums[3] = 5` because they are non-adjacent. 
 Thus, the total amount robbed is `4 + 5 = 9`.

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
    def rob(self, nums, colors):
        rob, skip = nums[0], 0
        for i in range(1, len(nums)):
            if colors[i] != colors[i - 1]:
                new_rob = max(rob, skip) + nums[i]
            else:
                new_rob = skip + nums[i]
            skip = max(rob, skip)
            rob = new_rob
        return max(rob, skip)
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
- [198. House Robber](../../0001-0500/0198-house-robber/)
- [213. House Robber II](../../0001-0500/0213-house-robber-ii/)
- [337. House Robber III](../../0001-0500/0337-house-robber-iii/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/house-robber-v/)
