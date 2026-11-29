# LeetCode 4112: Maximize Score After Zeroing Subtrees

**LeetCode Problem #4112 — Maximize Score After Zeroing Subtrees**
Solve LeetCode Maximize Score After Zeroing Subtrees using Python and Tree & Graph. This solution finds the optimal result using Depth-First Search (DFS) / Breadth-First Search (BFS) in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Maximize Score After Zeroing Subtrees |
| LeetCode | #4112 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | Depth-First Search (DFS) / Breadth-First Search (BFS) |
| Data Structure | Tree / Graph / Grid |
| Pattern | Tree & Graph |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an integer array `parent` of length `n` representing a rooted tree with nodes labeled from 0 to `n - 1`, where `parent[i]` denotes the parent of node `i`. The tree is rooted at node 0, so `parent[0] = -1`.

You are also given two integer arrays `op` and `score`, both of length `n`, where `op[i]` determines the operation allowed at node `i`, and `score[i]` represents its score.

You need to process each **non- leaf ** node `i` according to the following rules:

If `op[i] = 0`, you can choose **at most** one child of node `i` and set the scores of all nodes in that child's subtree to 0. 
 If `op[i] = 1`, you must choose **exactly** one child of node `i` and set the scores of all nodes in that child's subtree to 0.

Each non-leaf node must be processed exactly once. You may process the nodes in any order.

Return the **maximum possible sum** of the scores after performing the operations.

## Constraints
- `1 <= n <= 10^5`
- `n == parent.length == op.length == score.length`
- `parent[0] == -1`
- `0 <= parent[i] <= n - 1` for all `i` in `[1, n - 1]`
- `0 <= op[i] <= 1`
- `-10^4 <= score[i] <= 10^4`
- The input is generated such that the array `parent` represents a valid tree rooted at node 0.

## Examples
### Example 1
- **Input:** `parent = [-1,0,0,0,1,2,3,3], op = [1,1,0,0,1,1,0,1], score = [5,6,1,2,3,2,3,-3]`
- **Output:** `16`
- **Explanation:** One optimal way is to process the nodes in the following order: 

 
 Nodes 4, 5, 6, and 7

### Example 2
- **Input:** `parent = [-1,0,0], op = [0,0,0], score = [1,2,3]`
- **Output:** `6`
- **Explanation:** We only need to process node 0, since node 1 and node 2 are leaves. 
 Since `op[0] = 0`, we can choose to do nothing. 
 Therefore, all scores are preserved, giving the maximum possible sum of 6.

### Example 3
- **Input:** `parent = [-1], op = [1], score = [-10]`
- **Output:** `-10`
- **Explanation:** The only node in the tree is a leaf, so we can't process any node. 
 Therefore, the maximum possible score sum is -10.

## Key Insight
Leverage **Tree & Graph** with **Tree / Graph / Grid** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Maximize Score After Zeroing Subtrees**, we observe the problem requirements and utilize the **Tree & Graph** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `parent = [-1,0,0,0,1,2,3,3], op = [1,1,0,0,1,1,0,1], score = [5,6,1,2,3,2,3,-3]`.
2. **Processing Steps:** We apply **Depth-First Search (DFS) / Breadth-First Search (BFS)** using our **Tree / Graph / Grid**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `16`.
4. **Verification:** One optimal way is to process the nodes in the following order: 

 
 Nodes 4, 5, 6, and 7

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
    def maxScore(self, parent: list[int], op: list[int], score: list[int]) -> int:
        n = len(parent)
        children = [[] for _ in range(n)]
        for i in range(1, n):
            children[parent[i]].append(i)
            
        # Iterative BFS/DFS to get topological order (root to leaves)
        order = []
        stack = [0]
        while stack:
            u = stack.pop()
            order.append(u)
            for v in children[u]:
                stack.append(v)
                
        dp = [0] * n
        for u in reversed(order):
            if not children[u]:
                dp[u] = score[u]
            else:
                total_children = 0
                min_child = float('inf')
                for v in children[u]:
                    val = dp[v]
                    total_children += val
                    if val < min_child:
                        min_child = val
                        
                with_zero = score[u] + total_children - min_child
                if op[u] == 1:
                    dp[u] = with_zero
                else:
                    without_zero = score[u] + total_children
                    dp[u] = without_zero if without_zero > with_zero else with_zero
                    
        return dp[0]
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
- [1799. Maximize Score After N Operations](../../1501-2000/1799-maximize-score-after-n-operations/)
- [1005. Maximize Sum Of Array After K Negations](../../1001-1500/1005-maximize-sum-of-array-after-k-negations/)
- [2202. Maximize the Topmost Element After K Moves](../../2001-2500/2202-maximize-the-topmost-element-after-k-moves/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/maximize-score-after-zeroing-subtrees/)
