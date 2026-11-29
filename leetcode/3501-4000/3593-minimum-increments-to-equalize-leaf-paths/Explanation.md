# LeetCode 3593: Minimum Increments to Equalize Leaf Paths

**LeetCode Problem #3593 — Minimum Increments to Equalize Leaf Paths**
Solve LeetCode Minimum Increments to Equalize Leaf Paths using Python and Tree & Graph. This solution finds the optimal result using Depth-First Search (DFS) / Breadth-First Search (BFS) in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Increments to Equalize Leaf Paths |
| LeetCode | #3593 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | Depth-First Search (DFS) / Breadth-First Search (BFS) |
| Data Structure | Tree / Graph / Grid |
| Pattern | Tree & Graph |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an integer `n` and an undirected tree rooted at node 0 with `n` nodes numbered from 0 to `n - 1`. This is represented by a 2D array `edges` of length `n - 1`, where `edges[i] = [u_i, v_i]` indicates an edge from node `u_i` to `v_i` .

Each node `i` has an associated cost given by `cost[i]`, representing the cost to traverse that node.

The **score** of a path is defined as the sum of the costs of all nodes along the path.

Your goal is to make the scores of all **root-to-leaf** paths **equal** by **increasing** the cost of any number of nodes by **any non-negative** amount.

Return the **minimum** number of nodes whose cost must be increased to make all root-to-leaf path scores equal.

## Constraints
- `2 <= n <= 10^5`
- `edges.length == n - 1`
- `edges[i] == [u_i, v_i]`
- `0 <= u_i, v_i < n`
- `cost.length == n`
- `1 <= cost[i] <= 10^9`
- The input is generated such that `edges` represents a valid tree.

## Examples
### Example 1
- **Input:** `n = 3, edges = [[0,1],[0,2]], cost = [2,1,3]`
- **Output:** `1`
- **Explanation:** There are two root-to-leaf paths: 

 
 Path `0 &rarr; 1` has a score of `2 + 1 = 3`. 
 Path `0 &rarr; 2` has a score of `2 + 3 = 5`. 
 

 To make all root-to-leaf path scores equal to 5, increase the cost of node 1 by 2. 
Only one node is increased, so the output is 1.

### Example 2
- **Input:** `n = 3, edges = [[0,1],[1,2]], cost = [5,1,4]`
- **Output:** `0`
- **Explanation:** There is only one root-to-leaf path: 

 
 
 Path `0 &rarr; 1 &rarr; 2` has a score of `5 + 1 + 4 = 10`. 
 
 

 Since only one root-to-leaf path exists, all path costs are trivially equal, and the output is 0.

### Example 3
- **Input:** `n = 5, edges = [[0,4],[0,1],[1,2],[1,3]], cost = [3,4,1,1,7]`
- **Output:** `1`
- **Explanation:** There are three root-to-leaf paths: 

 
 Path `0 &rarr; 4` has a score of `3 + 7 = 10`. 
 Path `0 &rarr; 1 &rarr; 2` has a score of `3 + 4 + 1 = 8`. 
 Path `0 &rarr; 1 &rarr; 3` has a score of `3 + 4 + 1 = 8`. 
 

 To make all root-to-leaf path scores equal to 10, increase the cost of node 1 by 2. Thus, the output is 1.

## Key Insight
Leverage **Tree & Graph** with **Tree / Graph / Grid** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Minimum Increments to Equalize Leaf Paths**, we observe the problem requirements and utilize the **Tree & Graph** technique. We conduct a structured Breadth-First Search (BFS) or Depth-First Search (DFS) traversal, tracking visited nodes to process connections without cycles.

## Algorithm
1. Initialize queue/stack with initial node.
2. Pop current node, visit adjacent neighbors, and push valid unvisited nodes.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 3, edges = [[0,1],[0,2]], cost = [2,1,3]`.
2. **Processing Steps:** We apply **Depth-First Search (DFS) / Breadth-First Search (BFS)** using our **Tree / Graph / Grid**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `1`.
4. **Verification:** There are two root-to-leaf paths: 

 
 Path `0 &rarr; 1` has a score of `2 + 1 = 3`. 
 Path `0 &rarr; 2` has a score of `2 + 3 = 5`. 
 

 To make all root-to-leaf path scores equal to 5, increase the cost of node 1 by 2. 
Only one node is increased, so the output is 1.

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
    def minIncrease(self, n, edges, cost):
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        parent = [-1] * n
        order = [0]
        seen = [False] * n
        seen[0] = True
        for u in order:
            for v in adj[u]:
                if not seen[v]:
                    seen[v] = True
                    parent[v] = u
                    order.append(v)

        best = [0] * n
        ans = 0
        for u in reversed(order):
            mx = 0
            cnt_max = 0
            kids = 0
            for v in adj[u]:
                if v == parent[u]:
                    continue
                kids += 1
                if best[v] > mx:
                    mx = best[v]
                    cnt_max = 1
                elif best[v] == mx:
                    cnt_max += 1
            ans += kids - cnt_max
            best[u] = cost[u] + mx
        return ans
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
- [1080. Insufficient Nodes in Root to Leaf Paths](../../1001-1500/1080-insufficient-nodes-in-root-to-leaf-paths/)
- [2203. Minimum Weighted Subgraph With the Required Paths](../../2001-2500/2203-minimum-weighted-subgraph-with-the-required-paths/)
- [3553. Minimum Weighted Subgraph With the Required Paths II](../../3501-4000/3553-minimum-weighted-subgraph-with-the-required-paths-ii/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-increments-to-equalize-leaf-paths/)
