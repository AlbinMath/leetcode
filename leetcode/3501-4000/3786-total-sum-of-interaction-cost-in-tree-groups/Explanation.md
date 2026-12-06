# LeetCode 3786: Total Sum of Interaction Cost in Tree Groups

**LeetCode Problem #3786 — Total Sum of Interaction Cost in Tree Groups**
Solve LeetCode Total Sum of Interaction Cost in Tree Groups using Python and Binary Search. This solution finds the optimal result using Modified Binary Search in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Total Sum of Interaction Cost in Tree Groups |
| LeetCode | #3786 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | Modified Binary Search |
| Data Structure | Sorted Array |
| Pattern | Binary Search |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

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
Exploit sorted ordering or monotonic properties to eliminate half of the search space at each step in $O(\log n)$ time.

## Approach
To solve **Total Sum of Interaction Cost in Tree Groups**, we observe the problem requirements and utilize the **Tree & Graph** technique. We conduct a structured Breadth-First Search (BFS) or Depth-First Search (DFS) traversal, tracking visited nodes to process connections without cycles.

## Algorithm
1. Initialize queue/stack with initial node.
2. Pop current node, visit adjacent neighbors, and push valid unvisited nodes.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 3, edges = [[0,1],[1,2]], group = [1,1,1]`.
2. **Processing Steps:** We apply **Modified Binary Search** using our **Sorted Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `4`.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Sorted Array.

## Pattern
**Binary Search**

## Topics
- Binary Search
- Divide and Conquer
- Search Space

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
By utilizing **Binary Search**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Applying standard binary search without accounting for array rotation or duplicates.
2. Off-by-one errors when updating boundary pointers (`left = mid + 1` vs `right = mid - 1`).
3. Integer overflow during midpoint calculation (use `mid = left + (right - left) // 2`).

## Interview Notes
- **Tests:** Logarithmic search space reduction, boundary handling, and invariant preservation.
- **Follow-up:** How does performance change if the array contains duplicate elements?

## Related Problems
- [1130. Minimum Cost Tree From Leaf Values](../../1001-1500/1130-minimum-cost-tree-from-leaf-values/)
- [1595. Minimum Cost to Connect Two Groups of Points](../../1501-2000/1595-minimum-cost-to-connect-two-groups-of-points/)
- [2462. Total Cost to Hire K Workers](../../2001-2500/2462-total-cost-to-hire-k-workers/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/total-sum-of-interaction-cost-in-tree-groups/)
