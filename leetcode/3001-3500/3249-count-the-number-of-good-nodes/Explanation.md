# LeetCode 3249: Count the Number of Good Nodes

**LeetCode Problem #3249 — Count the Number of Good Nodes**
Solve LeetCode Count the Number of Good Nodes using JavaScript and Linked List. This solution finds the optimal result using Pointer Traversal & Node Manipulation in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count the Number of Good Nodes |
| LeetCode | #3249 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | Pointer Traversal & Node Manipulation |
| Data Structure | Linked List |
| Pattern | Linked List |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
There is an **undirected** tree with `n` nodes labeled from `0` to `n - 1`, and rooted at node `0`. You are given a 2D integer array `edges` of length `n - 1`, where `edges[i] = [a_i, b_i]` indicates that there is an edge between nodes `a_i` and `b_i` in the tree.

A node is **good** if all the subtrees rooted at its children have the same size.

Return the number of **good** nodes in the given tree.

A **subtree** of `treeName` is a tree consisting of a node in `treeName` and all of its descendants.

## Constraints
- `2 <= n <= 10^5`
- `edges.length == n - 1`
- `edges[i].length == 2`
- `0 <= a_i, b_i < n`
- The input is generated such that `edges` represents a valid tree.

## Examples
### Example 1
- **Input:** `edges = [[0,1],[0,2],[1,3],[1,4],[2,5],[2,6]]`
- **Output:** `7`
- **Explanation:** All of the nodes of the given tree are good.

### Example 2
- **Input:** `edges = [[0,1],[1,2],[2,3],[3,4],[0,5],[1,6],[2,7],[3,8]]`
- **Output:** `6`
- **Explanation:** There are 6 good nodes in the given tree. They are colored in the image above.

### Example 3
- **Input:** `edges = [[0,1],[1,2],[1,3],[1,4],[0,5],[5,6],[6,7],[7,8],[0,9],[9,10],[9,12],[10,11]]`
- **Output:** `12`
- **Explanation:** All nodes except node 9 are good.

## Key Insight
Leverage **Linked List** with **Linked List** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Count the Number of Good Nodes**, we observe the problem requirements and utilize the **Linked List** technique. We iterate through the inputs using **Pointer Traversal & Node Manipulation**, leveraging a **Linked List** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Linked List**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `edges = [[0,1],[0,2],[1,3],[1,4],[2,5],[2,6]]`.
2. **Processing Steps:** We apply **Pointer Traversal & Node Manipulation** using our **Linked List**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `7`.
4. **Verification:** All of the nodes of the given tree are good.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Linked List.

## Pattern
**Linked List**

## Topics
- Linked List
- Two Pointers

## Language
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var countGoodNodes = function(edges) {
    const n = edges.length + 1;
    const adj = Array.from({ length: n }, () => []);

    for (const [u, v] of edges) {
        adj[u].push(v);
        adj[v].push(u);
    }

    const parent = new Array(n).fill(-1);
    const order = [0];
    parent[0] = -2;

    for (let i = 0; i < order.length; i++) {
        const node = order[i];

        for (const nei of adj[node]) {
            if (nei === parent[node]) continue;

            parent[nei] = node;
            order.push(nei);
        }
    }

    const subtreeSize = new Array(n).fill(1);
    let goodNodes = 0;

    for (let i = n - 1; i >= 0; i--) {
        const node = order[i];

        let expectedSize = -1;
        let isGood = true;

        for (const child of adj[node]) {
            if (parent[child] !== node) continue;

            const childSize = subtreeSize[child];

            if (expectedSize === -1) {
                expectedSize = childSize;
            } else if (childSize !== expectedSize) {
                isGood = false;
            }

            subtreeSize[node] += childSize;
        }

        if (isGood) {
            goodNodes++;
        }
    }

    return goodNodes;
};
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
- [1448. Count Good Nodes in Binary Tree](../../1001-1500/1448-count-good-nodes-in-binary-tree/)
- [1530. Number of Good Leaf Nodes Pairs](../../1501-2000/1530-number-of-good-leaf-nodes-pairs/)
- [2581. Count Number of Possible Root Nodes](../../2501-3000/2581-count-number-of-possible-root-nodes/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-the-number-of-good-nodes/)
