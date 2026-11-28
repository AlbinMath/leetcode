# LeetCode 2432: The Employee That Worked on the Longest Task

**LeetCode Problem #2432 — The Employee That Worked on the Longest Task**
Solve LeetCode The Employee That Worked on the Longest Task using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | The Employee That Worked on the Longest Task |
| LeetCode | #2432 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
There are `n` employees, each with a unique id from `0` to `n - 1`.

You are given a 2D integer array `logs` where `logs[i] = [id_i, leaveTime_i]` where:

`id_i` is the id of the employee that worked on the `i^th` task, and 
 `leaveTime_i` is the time at which the employee finished the `i^th` task. All the values `leaveTime_i` are **unique**.

Note that the `i^th` task starts the moment right after the `(i - 1)^th` task ends, and the `0^th` task starts at time `0`.

Return *the id of the employee that worked the task with the longest time.* If there is a tie between two or more employees, return* the **smallest** id among them*.

## Constraints
- `2 <= n <= 500`
- `1 <= logs.length <= 500`
- `logs[i].length == 2`
- `0 <= id_i <= n - 1`
- `1 <= leaveTime_i <= 500`
- `id_i != id_i+1`
- `leaveTime_i` are sorted in a strictly increasing order.

## Examples
### Example 1
- **Input:** `n = 10, logs = [[0,3],[2,5],[0,9],[1,15]]`
- **Output:** `1`
- **Explanation:** Task 0 started at 0 and ended at 3 with 3 units of times.
Task 1 started at 3 and ended at 5 with 2 units of times.
Task 2 started at 5 and ended at 9 with 4 units of times.
Task 3 started at 9 and ended at 15 with 6 units of times.
The task with the longest time is task 3 and the employee with id 1 is the one that worked on it, so we return 1.

### Example 2
- **Input:** `n = 26, logs = [[1,1],[3,7],[2,12],[7,17]]`
- **Output:** `3`
- **Explanation:** Task 0 started at 0 and ended at 1 with 1 unit of times.
Task 1 started at 1 and ended at 7 with 6 units of times.
Task 2 started at 7 and ended at 12 with 5 units of times.
Task 3 started at 12 and ended at 17 with 5 units of times.
The tasks with the longest time is task 1. The employee that worked on it is 3, so we return 3.

### Example 3
- **Input:** `n = 2, logs = [[0,10],[1,20]]`
- **Output:** `0`
- **Explanation:** Task 0 started at 0 and ended at 10 with 10 units of times.
Task 1 started at 10 and ended at 20 with 10 units of times.
The tasks with the longest time are tasks 0 and 1. The employees that worked on them are 0 and 1, so we return the smallest id 0.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **The Employee That Worked on the Longest Task**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 10, logs = [[0,3],[2,5],[0,9],[1,15]]`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `1`.
4. **Verification:** Task 0 started at 0 and ended at 3 with 3 units of times.
Task 1 started at 3 and ended at 5 with 2 units of times.
Task 2 started at 5 and ended at 9 with 4 units of times.
Task 3 started at 9 and ended at 15 with 6 units of times.
The task with the longest time is task 3 and the employee with id 1 is the one that worked on it, so we return 1.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Array.

## Pattern
**Array / General**

## Topics
- Array

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
from typing import List

class Solution:
    def hardestWorker(self, n: int, logs: List[List[int]]) -> int:
        prev = 0
        best_time = 0
        best_id = n
        for emp, leave in logs:
            d = leave - prev
            if d > best_time or (d == best_time and emp < best_id):
                best_time = d
                best_id = emp
            prev = leave
        return best_id
```

## Why This Works
By utilizing **Array / General**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [2915. Length of the Longest Subsequence That Sums to Target](../../2501-3000/2915-length-of-the-longest-subsequence-that-sums-to-target/)
- [2981. Find Longest Special Substring That Occurs Thrice I](../../2501-3000/2981-find-longest-special-substring-that-occurs-thrice-i/)
- [2982. Find Longest Special Substring That Occurs Thrice II](../../2501-3000/2982-find-longest-special-substring-that-occurs-thrice-ii/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/the-employee-that-worked-on-the-longest-task/)
