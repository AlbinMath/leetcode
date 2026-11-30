# LeetCode 3939: Count Non Adjacent Subsets in a Rooted Tree

**LeetCode Problem #3939 — Count Non Adjacent Subsets in a Rooted Tree**
Solve LeetCode Count Non Adjacent Subsets in a Rooted Tree using Python and Tree & Graph. This solution finds the optimal result using Depth-First Search (DFS) / Breadth-First Search (BFS) in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count Non Adjacent Subsets in a Rooted Tree |
| LeetCode | #3939 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | Depth-First Search (DFS) / Breadth-First Search (BFS) |
| Data Structure | Tree / Graph / Grid |
| Pattern | Tree & Graph |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given a rooted tree with n nodes labeled from 0 to n - 1 , represented by an integer array parent of length n , where:

parent[0] = -1 (node 0 is the root). 
 For each 1 <= i < n , parent[i] is the parent of node i ( 0 <= parent[i] < i ).

You are also given an integer array nums of length n , where ` nums[i] ` is the value of node i , and an integer k .

A non-empty subset of nodes is called **valid** if:

The **sum** of the values of the selected nodes is **divisible** by k . 
 No **two** selected nodes are **adjacent** in the tree (no node and its direct parent are both included in the subset).

Return the number of valid subsets modulo `10^9 + 7`.

## Constraints
- n == parent.length == nums.length
- 1 <= n <= 1000
- parent[0] == -1
- For all 1 <= i < n :
- 0 <= parent[i] < i
- 1 <= nums[i] <= 10^9
- 1 <= k <= 100 ​​​​​​​​​​​​​​ ​​​​​​​

## Examples
### Example 1
- **Input:** `parent = [-1,0,1], nums = [1,2,3], k = 3`
- **Output:** `1`

### Example 2
- **Input:** `parent = [-1,0,0,0], nums = [2,1,2,1], k = 3`
- **Output:** `2`

## Key Insight
Leverage **Tree & Graph** with **Tree / Graph / Grid** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Count Non Adjacent Subsets in a Rooted Tree**, we observe the problem requirements and utilize the **Tree & Graph** technique. We perform a recursive Depth-First Search (DFS) traversal. The algorithm handles base cases at leaf nodes and aggregates results from subtrees back up to the root.

## Algorithm
1. Define base cases for null/leaf nodes.
2. Recursively traverse child nodes.
3. Combine child results to determine current node output.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `parent = [-1,0,1], nums = [1,2,3], k = 3`.
2. **Processing Steps:** We apply **Depth-First Search (DFS) / Breadth-First Search (BFS)** using our **Tree / Graph / Grid**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `1`.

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
    def countValidSubsets(self, parent, nums, k):
        MOD = 10**9 + 7
        n = len(parent)

        def conv(A, B):
            C = [0] * k
            for i, a in enumerate(A):
                if a:
                    for j, b in enumerate(B):
                        if b:
                            C[(i + j) % k] = (C[(i + j) % k] + a * b) % MOD
            return C

        one = [0] * k
        one[0] = 1
        acc0 = [one[:] for _ in range(n)]
        acc1 = [one[:] for _ in range(n)]

        ans = 0
        for u in range(n - 1, -1, -1):
            f0 = acc0[u]
            s = nums[u] % k
            f1 = [0] * k
            base = acc1[u]
            for r in range(k):
                if base[r]:
                    f1[(r + s) % k] = (f1[(r + s) % k] + base[r]) % MOD
            if u == 0:
                ans = (f0[0] + f1[0] - 1) % MOD
            else:
                p = parent[u]
                tot = [(f0[r] + f1[r]) % MOD for r in range(k)]
                acc0[p] = conv(acc0[p], tot)
                acc1[p] = conv(acc1[p], f0)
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
- [3165. Maximum Sum of Subsequence With Non-adjacent Elements](../../3001-3500/3165-maximum-sum-of-subsequence-with-non-adjacent-elements/)
- [3405. Count the Number of Arrays with K Matching Adjacent Elements](../../3001-3500/3405-count-the-number-of-arrays-with-k-matching-adjacent-elements/)
- [4043. Count Rotations With Exactly K Equal Adjacent Pairs](../../4001-4500/4043-count-rotations-with-exactly-k-equal-adjacent-pairs/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-non-adjacent-subsets-in-a-rooted-tree/)
