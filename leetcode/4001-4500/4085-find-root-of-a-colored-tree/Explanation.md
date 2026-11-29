# LeetCode 4085: Find Root of a Colored Tree

**LeetCode Problem #4085 — Find Root of a Colored Tree**
Solve LeetCode Find Root of a Colored Tree using Python and Tree & Graph. This solution finds the optimal result using Depth-First Search (DFS) / Breadth-First Search (BFS) in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Find Root of a Colored Tree |
| LeetCode | #4085 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | Depth-First Search (DFS) / Breadth-First Search (BFS) |
| Data Structure | Tree / Graph / Grid |
| Pattern | Tree & Graph |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an undirected **tree** of `n` nodes labeled from `0` to `n - 1`, represented by a 2D integer array `edges` of length `n - 1`, where `edges[i] = [u_i, v_i]` indicates that there is an undirected edge between nodes `u_i` and `v_i`.

You are also given a string `colors` of length `n`, where `colors[i]` is one of `'R'`, `'B'`, or `'W'`, and denotes the color of node `i`.

A node chosen as **root** must satisfy both of the following **conditions** once the tree is oriented away from it:

**Binary-tree property:** Every node has at most two children. 
 **Layered color pattern:** All nodes at the same depth have the same color. Starting at depth 0, these colors follow one of the three repeating sequences:
 
 `R &rarr; B &rarr; W &rarr; R &rarr; B &rarr; W &rarr; ...` 
 `B &rarr; W &rarr; R &rarr; B &rarr; W &rarr; R &rarr; ...` 
 `W &rarr; R &rarr; B &rarr; W &rarr; R &rarr; B &rarr; ...`

Return the **index** of any root that satisfies both conditions, or -1 if no such root exists.

A **tree** is a connected undirected graph with no cycles.

The **depth** of a node is the number of edges on the path from the root to that node. The root has depth 0. A **child** of a node is an adjacent node whose depth is one greater.

The **degree** of a node is the number of edges incident to it.

## Constraints
- `2 <= n <= 10^5`
- `edges.length == n - 1`
- `edges[i] = [u_i, v_i]`
- `0 <= u_i, v_i < n`
- `colors.length == n`
- `colors[i]` is one of `'R'`, `'B'`, `'W'`.
- The input graph is a tree and every node has degree at most three.

## Examples
### Example 1
- **Input:** `edges = [[3,1],[3,2],[1,4],[2,0]], colors = "BRRWB"`
- **Output:** `3`
- **Explanation:** Rooting at node 3 gives each node at most two children and every edge advances to the next color in the cycle (`W &rarr; R &rarr; B`), so return 3.

### Example 2
- **Input:** `edges = [[0,1],[1,2],[2,3]], colors = "RBRB"`
- **Output:** `-1`
- **Explanation:** No root satisfies the required color step on every edge, so return -1.

## Key Insight
Leverage **Tree & Graph** with **Tree / Graph / Grid** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Find Root of a Colored Tree**, we observe the problem requirements and utilize the **Tree & Graph** technique. We conduct a structured Breadth-First Search (BFS) or Depth-First Search (DFS) traversal, tracking visited nodes to process connections without cycles.

## Algorithm
1. Initialize queue/stack with initial node.
2. Pop current node, visit adjacent neighbors, and push valid unvisited nodes.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `edges = [[3,1],[3,2],[1,4],[2,0]], colors = "BRRWB"`.
2. **Processing Steps:** We apply **Depth-First Search (DFS) / Breadth-First Search (BFS)** using our **Tree / Graph / Grid**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `3`.
4. **Verification:** Rooting at node 3 gives each node at most two children and every edge advances to the next color in the cycle (`W &rarr; R &rarr; B`), so return 3.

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
    def findColoredRoot(self, edges: list[list[int]], colors: str) -> int:
        n = len(colors)
        cmap = {'R': 0, 'B': 1, 'W': 2}
        degree = [0] * n
        in_degree = [0] * n

        for u, v in edges:
            degree[u] += 1
            degree[v] += 1
            cu, cv = cmap[colors[u]], cmap[colors[v]]

            if (cu + 1) % 3 == cv:
                in_degree[v] += 1
                if in_degree[v] > 1:
                    return -1
            elif (cv + 1) % 3 == cu:
                in_degree[u] += 1
                if in_degree[u] > 1:
                    return -1
            else:
                return -1

        for i in range(n):
            if in_degree[i] == 0:
                return i if degree[i] <= 2 else -1

        return -1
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
- [501. Find Mode in Binary Search Tree](../../0501-1000/0501-find-mode-in-binary-search-tree/)
- [513. Find Bottom Left Tree Value](../../0501-1000/0513-find-bottom-left-tree-value/)
- [515. Find Largest Value in Each Tree Row](../../0501-1000/0515-find-largest-value-in-each-tree-row/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/find-root-of-a-colored-tree/)
