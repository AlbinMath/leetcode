# LeetCode 2718: Sum of Matrix After Queries

**LeetCode Problem #2718 — Sum of Matrix After Queries**
Solve LeetCode Sum of Matrix After Queries using Python and Tree & Graph. This solution finds the optimal result using Depth-First Search (DFS) / Breadth-First Search (BFS) in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Sum of Matrix After Queries |
| LeetCode | #2718 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | Depth-First Search (DFS) / Breadth-First Search (BFS) |
| Data Structure | Tree / Graph / Grid |
| Pattern | Tree & Graph |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an integer `n` and a **0-indexed** **2D array** `queries` where `queries[i] = [type_i, index_i, val_i]`.

Initially, there is a **0-indexed** `n x n` matrix filled with `0`'s. For each query, you must apply one of the following changes:

if `type_i == 0`, set the values in the row with `index_i` to `val_i`, overwriting any previous values. 
 if `type_i == 1`, set the values in the column with `index_i` to `val_i`, overwriting any previous values.

Return *the sum of integers in the matrix after all queries are applied*.

## Constraints
- `1 <= n <= 10^4`
- `1 <= queries.length <= 5 * 10^4`
- `queries[i].length == 3`
- `0 <= type_i <= 1`
- `0 <= index_i < n`
- `0 <= val_i <= 10^5`

## Examples
### Example 1
- **Input:** `n = 3, queries = [[0,0,1],[1,2,2],[0,2,3],[1,0,4]]`
- **Output:** `23`
- **Explanation:** The image above describes the matrix after each query. The sum of the matrix after all queries are applied is 23.

### Example 2
- **Input:** `n = 3, queries = [[0,0,4],[0,1,2],[1,0,1],[0,2,3],[1,2,1]]`
- **Output:** `17`
- **Explanation:** The image above describes the matrix after each query. The sum of the matrix after all queries are applied is 17.

## Key Insight
Leverage **Tree & Graph** with **Tree / Graph / Grid** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Sum of Matrix After Queries**, we observe the problem requirements and utilize the **Tree & Graph** technique. We conduct a structured Breadth-First Search (BFS) or Depth-First Search (DFS) traversal, tracking visited nodes to process connections without cycles.

## Algorithm
1. Initialize queue/stack with initial node.
2. Pop current node, visit adjacent neighbors, and push valid unvisited nodes.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 3, queries = [[0,0,1],[1,2,2],[0,2,3],[1,0,4]]`.
2. **Processing Steps:** We apply **Depth-First Search (DFS) / Breadth-First Search (BFS)** using our **Tree / Graph / Grid**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `23`.
4. **Verification:** The image above describes the matrix after each query. The sum of the matrix after all queries are applied is 23.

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
from typing import List

class Solution:
    def matrixSumQueries(self, n: int, queries: List[List[int]]) -> int:
        rows, cols = set(), set()
        res = 0
        for t, i, v in reversed(queries):
            if t == 0:
                if i not in rows:
                    res += v * (n - len(cols))
                    rows.add(i)
            else:
                if i not in cols:
                    res += v * (n - len(rows))
                    cols.add(i)
        return res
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
- [985. Sum of Even Numbers After Queries](../../0501-1000/0985-sum-of-even-numbers-after-queries/)
- [2569. Handling Sum Queries After Update](../../2501-3000/2569-handling-sum-queries-after-update/)
- [861. Score After Flipping Matrix](../../0501-1000/0861-score-after-flipping-matrix/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/sum-of-matrix-after-queries/)
