# LeetCode 4015: Weighted Sum of a Tree

**LeetCode Problem #4015 — Weighted Sum of a Tree**
Solve LeetCode Weighted Sum of a Tree using JavaScript and Tree & Graph. This solution finds the optimal result using Depth-First Search (DFS) / Breadth-First Search (BFS) in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Weighted Sum of a Tree |
| LeetCode | #4015 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | Depth-First Search (DFS) / Breadth-First Search (BFS) |
| Data Structure | Tree / Graph / Grid |
| Pattern | Tree & Graph |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an integer array `parent` of length `n` representing a rooted tree with nodes labeled from 0 to `n - 1`.

The tree is **rooted** at node 0, so `parent[0] = -1`. For each node `i` where `1 <= i <= n - 1`, `parent[i]` denotes the parent of node `i`.

You are also given an integer array `nums` of length `n`, where `nums[i]` denotes the value of node `i`.

The weight of a node `i` at depth `d` is `nums[i] * (h - d + 1)`, where `h` is the height of the tree.

Return the **sum** of the weights of all nodes in the tree.

The **depth** of a node is the number of nodes on the path from the root to that node, inclusive, with the root having depth 1.

The **height** of the tree is the maximum depth among all nodes in the tree.

## Constraints
- `1 <= n <= 10^5`
- `n == parent.length == nums.length`
- `parent[0] == -1`
- `0 <= parent[i] <= n - 1` for all `i` in `[1, n - 1]`
- `1 <= nums[i] <= 10^6`
- The input is generated such that the array `parent` represents a valid tree rooted at node 0.

## Examples
### Example 1
- **Input:** `parent = [-1,0,0,0,2,2], nums = [5,2,3,1,4,6]`
- **Output:** `37`
- **Explanation:** The height of the tree is 3. 

 
 
 
 Node 
 `nums[i]` 
 Depth (`d`) 
 Weight 
 
 
 0 
 5 
 1 
 `5 * (3 - 1 + 1) = 15` 
 
 
 1 
 2 
 2 
 `2 * (3 - 2 + 1) = 4` 
 
 
 2 
 3 
 2 
 `3 * (3 - 2 + 1) = 6` 
 
 
 3 
 1 
 2 
 `1 * (3 - 2 + 1) = 2` 
 
 
 4 
 4 
 3 
 `4 * (3 - 3 + 1) = 4` 
 
 
 5 
 6 
 3 
 `6 * (3 - 3 + 1) = 6` 
 
 
 

 The sum of all node weights is `15 + 4 + 6 + 2 + 4 + 6 = 37`.

### Example 2
- **Input:** `parent = [-1,0,1,2], nums = [1,2,3,4]`
- **Output:** `20`
- **Explanation:** The height of the tree is 4. 

 
 
 
 Node 
 `nums[i]` 
 Depth (`d`) 
 Weight 
 
 
 0 
 1 
 1 
 `1 * (4 - 1 + 1) = 4` 
 
 
 1 
 2 
 2 
 `2 * (4 - 2 + 1) = 6` 
 
 
 2 
 3 
 3 
 `3 * (4 - 3 + 1) = 6` 
 
 
 3 
 4 
 4 
 `4 * (4 - 4 + 1) = 4` 
 
 
 

 The sum of all node weights is `4 + 6 + 6 + 4 = 20`.

## Key Insight
Leverage **Tree & Graph** with **Tree / Graph / Grid** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Weighted Sum of a Tree**, we observe the problem requirements and utilize the **Tree & Graph** technique. We conduct a structured Breadth-First Search (BFS) or Depth-First Search (DFS) traversal, tracking visited nodes to process connections without cycles.

## Algorithm
1. Initialize queue/stack with initial node.
2. Pop current node, visit adjacent neighbors, and push valid unvisited nodes.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `parent = [-1,0,0,0,2,2], nums = [5,2,3,1,4,6]`.
2. **Processing Steps:** We apply **Depth-First Search (DFS) / Breadth-First Search (BFS)** using our **Tree / Graph / Grid**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `37`.
4. **Verification:** The height of the tree is 3. 

 
 
 
 Node 
 `nums[i]` 
 Depth (`d`) 
 Weight 
 
 
 0 
 5 
 1 
 `5 * (3 - 1 + 1) = 15` 
 
 
 1 
 2 
 2 
 `2 * (3 - 2 + 1) = 4` 
 
 
 2 
 3 
 2 
 `3 * (3 - 2 + 1) = 6` 
 
 
 3 
 1 
 2 
 `1 * (3 - 2 + 1) = 2` 
 
 
 4 
 4 
 3 
 `4 * (3 - 3 + 1) = 4` 
 
 
 5 
 6 
 3 
 `6 * (3 - 3 + 1) = 6` 
 
 
 

 The sum of all node weights is `15 + 4 + 6 + 2 + 4 + 6 = 37`.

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
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var weightedSum = function(parent, nums) {
    const n = parent.length;

    const children = Array.from({ length: n }, () => []);

    for (let i = 1; i < n; i++) {
        children[parent[i]].push(i);
    }

    const depth = Array(n).fill(0);
    const queue = [0];

    depth[0] = 1;

    let height = 1;
    let head = 0;

    while (head < queue.length) {
        const node = queue[head++];

        for (const child of children[node]) {
            depth[child] = depth[node] + 1;

            height = Math.max(height, depth[child]);

            queue.push(child);
        }
    }

    let result = 0;

    for (let i = 0; i < n; i++) {
        result += nums[i] * (height - depth[i] + 1);
    }

    return result;
};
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
[View problem on LeetCode](https://leetcode.com/problems/weighted-sum-of-a-tree/)
