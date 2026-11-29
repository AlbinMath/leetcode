# LeetCode 3786: Total Sum of Interaction Cost in Tree Groups

**LeetCode Problem #3786 — Total Sum of Interaction Cost in Tree Groups**
Solve LeetCode Total Sum of Interaction Cost in Tree Groups using Python and Tree & Graph. This solution finds the optimal result using Depth-First Search (DFS) / Breadth-First Search (BFS) in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Total Sum of Interaction Cost in Tree Groups |
| LeetCode | #3786 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | Depth-First Search (DFS) / Breadth-First Search (BFS) |
| Data Structure | Tree / Graph / Grid |
| Pattern | Tree & Graph |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an integer `n` and an undirected tree with `n` nodes numbered from 0 to `n - 1`. This is represented by a 2D array `edges` of length `n - 1`, where `edges[i] = [u_i, v_i]` indicates an undirected edge between nodes `u_i` and `v_i`.

You are also given an integer array `group` of length `n`, where `group[i]` denotes the group label assigned to node `i`.

Two nodes `u` and `v` are considered part of the same group if `group[u] == group[v]`. 
 The **interaction cost** between `u` and `v` is defined as the number of edges on the unique path connecting them in the tree.

Return an integer denoting the **sum** of interaction costs over all **unordered** pairs `(u, v)` with `u != v` such that `group[u] == group[v]`.

## Constraints
- `1 <= n <= 10^5`
- `edges.length == n - 1`
- `edges[i] = [u_i, v_i]`
- `0 <= u_i, v_i <= n - 1`
- `group.length == n`
- `1 <= group[i] <= 20`
- The input is generated such that `edges` represents a valid tree.

## Examples
### Example 1
- **Input:** `n = 3, edges = [[0,1],[1,2]], group = [1,1,1]`
- **Output:** `4`

### Example 2
- **Input:** `n = 3, edges = [[0,1],[1,2]], group = [3,2,3]`
- **Output:** `2`
- **Explanation:** Nodes 0 and 2 belong to group 3. The interaction cost between this pair is 2. 
 Node 1 belongs to a different group and forms no valid pair. Therefore, the total interaction cost is 2.

### Example 3
- **Input:** `n = 4, edges = [[0,1],[0,2],[0,3]], group = [1,1,4,4]`
- **Output:** `3`
- **Explanation:** Nodes belonging to the same groups and their interaction costs are: 

 
 Group 1: Nodes `(0, 1)`: 1 
 Group 4: Nodes `(2, 3)`: 2 
 

 Thus, the total interaction cost is `1 + 2 = 3`.

### Example 4
- **Input:** `n = 2, edges = [[0,1]], group = [9,8]`
- **Output:** `0`
- **Explanation:** All nodes belong to different groups and there are no valid pairs. Therefore, the total interaction cost is 0.

## Key Insight
Leverage **Tree & Graph** with **Tree / Graph / Grid** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Total Sum of Interaction Cost in Tree Groups**, we observe the problem requirements and utilize the **Tree & Graph** technique. We conduct a structured Breadth-First Search (BFS) or Depth-First Search (DFS) traversal, tracking visited nodes to process connections without cycles.

## Algorithm
1. Initialize queue/stack with initial node.
2. Pop current node, visit adjacent neighbors, and push valid unvisited nodes.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 3, edges = [[0,1],[1,2]], group = [1,1,1]`.
2. **Processing Steps:** We apply **Depth-First Search (DFS) / Breadth-First Search (BFS)** using our **Tree / Graph / Grid**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `4`.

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
    def interactionCosts(self, n, edges, group):
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        G = 20
        tot = [0] * G
        cnt = [[0] * G for _ in range(n)]
        for i, g in enumerate(group):
            tot[g - 1] += 1
            cnt[i][g - 1] = 1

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

        ans = 0
        for u in reversed(order):
            p = parent[u]
            if p == -1:
                continue
            cu = cnt[u]
            cp = cnt[p]
            for g in range(G):
                c = cu[g]
                if c:
                    ans += c * (tot[g] - c)
                    cp[g] += c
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
- [124. Binary Tree Maximum Path Sum](../../0001-0500/0124-binary-tree-maximum-path-sum/)
- [834. Sum of Distances in Tree](../../0501-1000/0834-sum-of-distances-in-tree/)
- [1038. Binary Search Tree to Greater Sum Tree](../../1001-1500/1038-binary-search-tree-to-greater-sum-tree/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/total-sum-of-interaction-cost-in-tree-groups/)
