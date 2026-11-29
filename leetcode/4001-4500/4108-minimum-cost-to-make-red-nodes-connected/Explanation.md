# LeetCode 4108: Minimum Cost to Make Red Nodes Connected

**LeetCode Problem #4108 — Minimum Cost to Make Red Nodes Connected**
Solve LeetCode Minimum Cost to Make Red Nodes Connected using Python and Linked List. This solution finds the optimal result using Pointer Traversal & Node Manipulation in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Cost to Make Red Nodes Connected |
| LeetCode | #4108 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | Pointer Traversal & Node Manipulation |
| Data Structure | Linked List |
| Pattern | Linked List |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer `n` representing a tree with `n` nodes, where the nodes are numbered from 0 to `n - 1` and the tree is **rooted** at node 0. The tree is represented by a 2D array `edges` of length `n - 1`, where `edges[i] = [u_i, v_i]` indicates an **undirected** edge between nodes `u_i` and `v_i`.

You are also given a string `colors` of length `n`, where `colors[i]` represents the color of node `i`: `'R'` if it is Red, or `'B'` if it is Blue.

You may **flip** the color of any node: from `'R'` to `'B'`, or from `'B'` to `'R'`. Flipping node `u` incurs a cost equal to the size of the subtree of node `u`.

Your goal is to perform flips so the **Red** nodes form a **single** **connected** **component** in the tree. Blue nodes may be disconnected. A configuration with no Red nodes is also considered valid.

Return the **minimum total cost** required to achieve this.

## Constraints
- `1 <= n <= 10^5`
- `n == colors.length`
- `colors[i]` is either `'R'` or `'B'`.
- `edges.length == n - 1`
- `edges[i] = [u_i, v_i]`
- `0 <= u_i, v_i <= n - 1`
- The input is generated such that `edges` represents a valid tree.

## Examples
### Example 1
- **Input:** `n = 3, colors = "RBR", edges = [[0,1],[1,2]]`
- **Output:** `1`
- **Explanation:** There are two Red nodes (0 and 2) that are not connected to each other. 
 We can flip node 2 from `'R'` (Red) to `'B'` (Blue). The subtree size of node 2 is 1, so the cost is 1. 
 After this flip only node 0 remains Red, forming exactly one connected Red component.

### Example 2
- **Input:** `n = 3, colors = "RBR", edges = [[0,1],[0,2]]`
- **Output:** `0`
- **Explanation:** ​​​​​​​ 

 

 
 There are two Red nodes (0 and 2) that are already connected to each other. 
 No flips are needed since all Red nodes already form a single connected group. Thus, the minimum total cost is 0.

### Example 3
- **Input:** `n = 4, colors = "BRRR", edges = [[0,1],[0,2],[0,3]]`
- **Output:** `2`
- **Explanation:** ​​​​​​​ 

 

 
 There are three Red nodes (1, 2 and 3), which are not connected to each other. 
 All three Red nodes are leaves and are disconnected from one another. 
 To obtain a single Red group, we keep one Red leaf and flip the other two to Blue. 
 Each leaf subtree size is 1, so flipping any two costs 2.

### Example 4
- **Input:** `n = 3, colors = "BBB", edges = [[0,1],[1,2]]`
- **Output:** `0`

## Key Insight
Leverage **Linked List** with **Linked List** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Minimum Cost to Make Red Nodes Connected**, we observe the problem requirements and utilize the **Linked List** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 3, colors = "RBR", edges = [[0,1],[1,2]]`.
2. **Processing Steps:** We apply **Pointer Traversal & Node Manipulation** using our **Linked List**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `1`.
4. **Verification:** There are two Red nodes (0 and 2) that are not connected to each other. 
 We can flip node 2 from `'R'` (Red) to `'B'` (Blue). The subtree size of node 2 is 1, so the cost is 1. 
 After this flip only node 0 remains Red, forming exactly one connected Red component.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Linked List.

## Pattern
**Linked List**

## Topics
- Linked List
- Two Pointers

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
class Solution:
    def minCost(self, n: int, colors: str, edges: list[list[int]]) -> int:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
            
        # Iterative DFS to build parent pointers and post-order sequence
        parent = [-1] * n
        order = []
        stack = [0]
        while stack:
            u = stack.pop()
            order.append(u)
            for v in adj[u]:
                if v != parent[u]:
                    parent[v] = u
                    stack.append(v)
                    
        sz = [1] * n
        clear = [0] * n
        keep = [0] * n
        
        for u in reversed(order):
            child_clear_sum = 0
            child_min_sum = 0
            for v in adj[u]:
                if v != parent[u]:
                    sz[u] += sz[v]
                    child_clear_sum += clear[v]
                    child_min_sum += min(clear[v], keep[v])
                    
            if colors[u] == 'R':
                clear[u] = sz[u] + child_clear_sum
                keep[u] = child_min_sum
            else:
                clear[u] = child_clear_sum
                keep[u] = sz[u] + child_min_sum
                
        base_clear = clear[0]
        ans = base_clear
        for u in range(n):
            cost = base_clear - clear[u] + keep[u]
            if cost < ans:
                ans = cost
                
        return ans
```

## Why This Works
By utilizing **Linked List**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [1368. Minimum Cost to Make at Least One Valid Path in a Grid](../../1001-1500/1368-minimum-cost-to-make-at-least-one-valid-path-in-a-grid/)
- [2448. Minimum Cost to Make Array Equal](../../2001-2500/2448-minimum-cost-to-make-array-equal/)
- [2499. Minimum Total Cost to Make Arrays Unequal](../../2001-2500/2499-minimum-total-cost-to-make-arrays-unequal/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-cost-to-make-red-nodes-connected/)
