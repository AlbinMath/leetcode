# LeetCode 4015: Weighted Sum of a Tree

**LeetCode Problem #4015 — Weighted Sum of a Tree**
Solve LeetCode Weighted Sum of a Tree using JavaScript and Binary Search. This solution finds the optimal result using Modified Binary Search in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Weighted Sum of a Tree |
| LeetCode | #4015 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | Modified Binary Search |
| Data Structure | Sorted Array |
| Pattern | Binary Search |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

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
Exploit sorted ordering or monotonic properties to eliminate half of the search space at each step in $O(\log n)$ time.

## Approach
To solve **Weighted Sum of a Tree**, we observe the problem requirements and utilize the **Tree & Graph** technique. We conduct a structured Breadth-First Search (BFS) or Depth-First Search (DFS) traversal, tracking visited nodes to process connections without cycles.

## Algorithm
1. Initialize queue/stack with initial node.
2. Pop current node, visit adjacent neighbors, and push valid unvisited nodes.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `parent = [-1,0,0,0,2,2], nums = [5,2,3,1,4,6]`.
2. **Processing Steps:** We apply **Modified Binary Search** using our **Sorted Array**:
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
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Sorted Array.

## Pattern
**Binary Search**

## Topics
- Binary Search
- Divide and Conquer
- Search Space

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
By utilizing **Binary Search**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Applying standard binary search without accounting for array rotation or duplicates.
2. Off-by-one errors when updating boundary pointers (`left = mid + 1` vs `right = mid - 1`).
3. Integer overflow during midpoint calculation (use `mid = left + (right - left) // 2`).

## Interview Notes
- **Tests:** Logarithmic search space reduction, boundary handling, and invariant preservation.
- **Follow-up:** How does performance change if the array contains duplicate elements?

## Related Problems
- [3067. Count Pairs of Connectable Servers in a Weighted Tree Network](../../3001-3500/3067-count-pairs-of-connectable-servers-in-a-weighted-tree-network/)
- [3515. Shortest Path in a Weighted Tree](../../3501-4000/3515-shortest-path-in-a-weighted-tree/)
- [3585. Find Weighted Median Node in Tree](../../3501-4000/3585-find-weighted-median-node-in-tree/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/weighted-sum-of-a-tree/)
