# LeetCode 3965: Finish Time of Tasks I

**LeetCode Problem #3965 — Finish Time of Tasks I**
Solve LeetCode Finish Time of Tasks I using Python and Tree & Graph. This solution finds the optimal result using Depth-First Search (DFS) / Breadth-First Search (BFS) in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Finish Time of Tasks I |
| LeetCode | #3965 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | Depth-First Search (DFS) / Breadth-First Search (BFS) |
| Data Structure | Tree / Graph / Grid |
| Pattern | Tree & Graph |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an integer `n` representing the number of tasks in a project, numbered from 0 to `n - 1`. These tasks are connected as a **tree** rooted at task 0. This is represented by a 2D integer array `edges` of length `n - 1`, where `edges[i] = [u_i, v_i]` indicates that task `u_i` is the parent of task `v_i`.

You are also given an array `baseTime` of length `n`, where `baseTime[i]` represents the time to complete task `i`.

The **finish time** of each task is calculated as follows:

Leaf task: The finish time is `baseTime[i]`. 
 Non-leaf task:
 
 Let `earliest` be the **minimum** finish time among its children, and `latest` be the **maximum** finish time among its children. 
 Let `ownDuration` be `(latest - earliest) + baseTime[i]`. 
 The finish time of task `i` is `latest + ownDuration`.

Return the finish time of the root task 0.

## Constraints
- `1 <= n <= 10^5`
- `edges.length = n - 1`
- `edges[i] == [u_i, v_i]`
- `0 <= u_i, v_i <= n - 1`
- `u_i != v_i`
- The input is generated such that `edges` represents a valid tree.
- `baseTime.length == n`
- `1 <= baseTime[i] <= 10^5`​​​​​​​
- The finish time of every task is guaranteed to be less than `2^53`.

## Examples
### Example 1
- **Input:** `n = 3, edges = [[0,1],[1,2]], baseTime = [9,5,3]`
- **Output:** `17`
- **Explanation:** 0 9 1 5 2 3 

 
 Task 2 is a leaf, so its finish time is `baseTime[2] = 3`. 
 Task 1 has one child task 2:
 
 `earliest = latest = 3` 
 `ownDuration = (latest - earliest) + baseTime[1] = 5` 
 Finish time of task 1 is `3 + 5 = 8` 
 
 
 Task 0 has one child with finish time 8:
 
 `earliest = latest = 8` 
 `ownDuration = (latest - earliest) + baseTime[0] = 9` 
 Finish time of task 0 is `8 + 9 = 17`

### Example 2
- **Input:** `n = 3, edges = [[0,1],[0,2]], baseTime = [4,7,6]`
- **Output:** `12`
- **Explanation:** 0 4 1 7 2 6 

 
 Task 1 is a leaf, so its finish time is `baseTime[1] = 7`. 
 Task 2 is a leaf, so its finish time is `baseTime[2] = 6`. 
 Task 0 has two children with finish times 7 and 6:
 
 `earliest = 6`, `latest = 7` 
 `ownDuration = (latest - earliest) + baseTime[0] = (7 - 6) + 4 = 5` 
 Finish time of task 0 is `latest + ownDuration = 7 + 5 = 12`

### Example 3
- **Input:** `n = 4, edges = [[0,1],[0,2],[2,3]], baseTime = [5,8,2,1]`
- **Output:** `18`
- **Explanation:** Task 1 is a leaf, so its finish time is `baseTime[1] = 8`. 
 Task 3 is a leaf, so its finish time is `baseTime[3] = 1`. 
 Task 2 has one child task 3:
 
 `earliest = latest = 1` 
 `ownDuration = (latest - earliest) + baseTime[2] = 0 + 2 = 2` 
 Finish time of task 2 is `latest + ownDuration = 1 + 2 = 3` 
 
 
 Task 0 has two children with finish times 8 and 3:
 
 `earliest = 3`, `latest = 8` 
 `ownDuration = (latest - earliest) + baseTime[0] = (8 - 3) + 5 = 10` 
 Finish time of task 0 is `latest + ownDuration = 8 + 10 = 18`

## Key Insight
Leverage **Tree & Graph** with **Tree / Graph / Grid** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Finish Time of Tasks I**, we observe the problem requirements and utilize the **Tree & Graph** technique. We conduct a structured Breadth-First Search (BFS) or Depth-First Search (DFS) traversal, tracking visited nodes to process connections without cycles.

## Algorithm
1. Initialize queue/stack with initial node.
2. Pop current node, visit adjacent neighbors, and push valid unvisited nodes.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 3, edges = [[0,1],[1,2]], baseTime = [9,5,3]`.
2. **Processing Steps:** We apply **Depth-First Search (DFS) / Breadth-First Search (BFS)** using our **Tree / Graph / Grid**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `17`.
4. **Verification:** 0 9 1 5 2 3 

 
 Task 2 is a leaf, so its finish time is `baseTime[2] = 3`. 
 Task 1 has one child task 2:
 
 `earliest = latest = 3` 
 `ownDuration = (latest - earliest) + baseTime[1] = 5` 
 Finish time of task 1 is `3 + 5 = 8` 
 
 
 Task 0 has one child with finish time 8:
 
 `earliest = latest = 8` 
 `ownDuration = (latest - earliest) + baseTime[0] = 9` 
 Finish time of task 0 is `8 + 9 = 17`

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
    def finishTime(self, n, edges, baseTime):
        children = [[] for _ in range(n)]
        for u, v in edges:
            children[u].append(v)

        order = [0]
        for u in order:
            order.extend(children[u])

        fin = [0] * n
        for u in reversed(order):
            ch = children[u]
            if not ch:
                fin[u] = baseTime[u]
            else:
                lo = min(fin[c] for c in ch)
                hi = max(fin[c] for c in ch)
                fin[u] = hi + (hi - lo) + baseTime[u]
        return fin[0]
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
- [1665. Minimum Initial Energy to Finish Tasks](../../1501-2000/1665-minimum-initial-energy-to-finish-tasks/)
- [1986. Minimum Number of Work Sessions to Finish the Tasks](../../1501-2000/1986-minimum-number-of-work-sessions-to-finish-the-tasks/)
- [2589. Minimum Time to Complete All Tasks](../../2501-3000/2589-minimum-time-to-complete-all-tasks/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/finish-time-of-tasks-i/)
