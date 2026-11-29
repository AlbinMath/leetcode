# LeetCode 3544: Subtree Inversion Sum

**LeetCode Problem #3544 — Subtree Inversion Sum**
Solve LeetCode Subtree Inversion Sum using Python and Tree & Graph. This solution finds the optimal result using Depth-First Search (DFS) / Breadth-First Search (BFS) in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Subtree Inversion Sum |
| LeetCode | #3544 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | Depth-First Search (DFS) / Breadth-First Search (BFS) |
| Data Structure | Tree / Graph / Grid |
| Pattern | Tree & Graph |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an undirected tree rooted at node `0`, with `n` nodes numbered from 0 to `n - 1`. The tree is represented by a 2D integer array `edges` of length `n - 1`, where `edges[i] = [u_i, v_i]` indicates an edge between nodes `u_i` and `v_i`.

You are also given an integer array `nums` of length `n`, where `nums[i]` represents the value at node `i`, and an integer `k`.

You may perform **inversion operations** on a subset of nodes subject to the following rules:

Subtree Inversion Operation:

When you invert a node, every value in the subtree rooted at that node is multiplied by -1.

Distance Constraint on Inversions:

You may only invert a node if it is "sufficiently far" from any other inverted node.

Specifically, if you invert two nodes `a` and `b` such that one is an ancestor of the other (i.e., if `LCA(a, b) = a` or `LCA(a, b) = b`), then the distance (the number of edges on the unique path between them) must be at least `k`.

Return the **maximum** possible **sum** of the tree's node values after applying **inversion operations**.

## Constraints
- `2 <= n <= 5 * 10^4`
- `edges.length == n - 1`
- `edges[i] = [u_i, v_i]`
- `0 <= u_i, v_i < n`
- `nums.length == n`
- `-5 * 10^4 <= nums[i] <= 5 * 10^4`
- `1 <= k <= 50`
- The input is generated such that `edges` represents a valid tree.

## Examples
### Example 1
- **Input:** `edges = [[0,1],[0,2],[1,3],[1,4],[2,5],[2,6]], nums = [4,-8,-6,3,7,-2,5], k = 2`
- **Output:** `27`
- **Explanation:** Apply inversion operations at nodes 0, 3, 4 and 6. 
 The final nums array is [-4, 8, 6, 3, 7, 2, 5] , and the total sum is 27.

### Example 2
- **Input:** `edges = [[0,1],[1,2],[2,3],[3,4]], nums = [-1,3,-2,4,-5], k = 2`
- **Output:** `9`
- **Explanation:** Apply the inversion operation at node 4. 
 The final nums array becomes [-1, 3, -2, 4, 5] , and the total sum is 9.

### Example 3
- **Input:** `edges = [[0,1],[0,2]], nums = [0,-1,-2], k = 3`
- **Output:** `3`
- **Explanation:** Apply inversion operations at nodes 1 and 2.

## Key Insight
Leverage **Tree & Graph** with **Tree / Graph / Grid** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Subtree Inversion Sum**, we observe the problem requirements and utilize the **Tree & Graph** technique. We decompose the problem into overlapping subproblems using a **Tree / Graph / Grid**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `edges = [[0,1],[0,2],[1,3],[1,4],[2,5],[2,6]], nums = [4,-8,-6,3,7,-2,5], k = 2`.
2. **Processing Steps:** We apply **Depth-First Search (DFS) / Breadth-First Search (BFS)** using our **Tree / Graph / Grid**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `27`.
4. **Verification:** Apply inversion operations at nodes 0, 3, 4 and 6. 
 The final nums array is [-4, 8, 6, 3, 7, 2, 5] , and the total sum is 27.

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
    def subtreeInversionSum(self, edges, nums, k):
        n = len(nums)
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        parent = [-1] * n
        order = []
        stack = [0]
        seen = [False] * n
        seen[0] = True
        while stack:
            u = stack.pop()
            order.append(u)
            for v in adj[u]:
                if not seen[v]:
                    seen[v] = True
                    parent[v] = u
                    stack.append(v)

        dp = [None] * n
        children = [[] for _ in range(n)]
        for v in range(1, n):
            pass
        for u in range(n):
            if parent[u] != -1:
                children[parent[u]].append(u)

        for u in reversed(order):
            cur = [[0] * (k + 1) for _ in range(2)]

            for s in range(2):
                val = nums[u] if s == 0 else -nums[u]
                inv_children = 0
                for c in children[u]:
                    inv_children += dp[c][s ^ 1][1]

                for d in range(1, k + 1):
                    nd = min(d + 1, k)
                    keep = val
                    for c in children[u]:
                        keep += dp[c][s][nd]
                    best = keep
                    if d == k:
                        best = max(best, -val + inv_children)
                    cur[s][d] = best

            dp[u] = cur
            for c in children[u]:
                dp[c] = None

        return dp[0][0][k]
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
- [508. Most Frequent Subtree Sum](../../0501-1000/0508-most-frequent-subtree-sum/)
- [3768. Minimum Inversion Count in Subarrays of Fixed Length](../../3501-4000/3768-minimum-inversion-count-in-subarrays-of-fixed-length/)
- [1. Two Sum](../../0001-0500/0001-two-sum/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/subtree-inversion-sum/)
