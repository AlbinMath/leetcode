# LeetCode 2585: Number of Ways to Earn Points

**LeetCode Problem #2585 — Number of Ways to Earn Points**
Solve LeetCode Number of Ways to Earn Points using Python and Dynamic Programming. This solution finds the optimal result using Memoization & State Transition in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Number of Ways to Earn Points |
| LeetCode | #2585 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | Memoization & State Transition |
| Data Structure | DP Table / Array |
| Pattern | Dynamic Programming |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
There is a test that has `n` types of questions. You are given an integer `target` and a **0-indexed** 2D integer array `types` where `types[i] = [count_i, marks_i]` indicates that there are `count_i` questions of the `i^th` type, and each one of them is worth `marks_i` points.

Return *the number of ways you can earn **exactly** *`target`* points in the exam*. Since the answer may be too large, return it **modulo** `10^9 + 7`.

**Note** that questions of the same type are indistinguishable.

For example, if there are `3` questions of the same type, then solving the `1^st` and `2^nd` questions is the same as solving the `1^st` and `3^rd` questions, or the `2^nd` and `3^rd` questions.

## Constraints
- `1 <= target <= 1000`
- `n == types.length`
- `1 <= n <= 50`
- `types[i].length == 2`
- `1 <= count_i, marks_i <= 50`

## Examples
### Example 1
- **Input:** `target = 6, types = [[6,1],[3,2],[2,3]]`
- **Output:** `7`
- **Explanation:** You can earn 6 points in one of the seven ways:
- Solve 6 questions of the 0^th type: 1 + 1 + 1 + 1 + 1 + 1 = 6
- Solve 4 questions of the 0^th type and 1 question of the 1^st type: 1 + 1 + 1 + 1 + 2 = 6
- Solve 2 questions of the 0^th type and 2 questions of the 1^st type: 1 + 1 + 2 + 2 = 6
- Solve 3 questions of the 0^th type and 1 question of the 2^nd type: 1 + 1 + 1 + 3 = 6
- Solve 1 question of the 0^th type, 1 question of the 1^st type and 1 question of the 2^nd type: 1 + 2 + 3 = 6
- Solve 3 questions of the 1^st type: 2 + 2 + 2 = 6
- Solve 2 questions of the 2^nd type: 3 + 3 = 6

### Example 2
- **Input:** `target = 5, types = [[50,1],[50,2],[50,5]]`
- **Output:** `4`
- **Explanation:** You can earn 5 points in one of the four ways:
- Solve 5 questions of the 0^th type: 1 + 1 + 1 + 1 + 1 = 5
- Solve 3 questions of the 0^th type and 1 question of the 1^st type: 1 + 1 + 1 + 2 = 5
- Solve 1 questions of the 0^th type and 2 questions of the 1^st type: 1 + 2 + 2 = 5
- Solve 1 question of the 2^nd type: 5

### Example 3
- **Input:** `target = 18, types = [[6,1],[3,2],[2,3]]`
- **Output:** `1`
- **Explanation:** You can only earn 18 points by answering all questions.

## Key Insight
Break down the main problem into overlapping subproblems, storing optimal intermediate states in a DP table or memoization array to avoid re-computation.

## Approach
To solve **Number of Ways to Earn Points**, we observe the problem requirements and utilize the **Array / General** technique. We decompose the problem into overlapping subproblems using a **Array**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `target = 6, types = [[6,1],[3,2],[2,3]]`.
2. **Processing Steps:** We apply **Memoization & State Transition** using our **DP Table / Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `7`.
4. **Verification:** You can earn 6 points in one of the seven ways:
- Solve 6 questions of the 0^th type: 1 + 1 + 1 + 1 + 1 + 1 = 6
- Solve 4 questions of the 0^th type and 1 question of the 1^st type: 1 + 1 + 1 + 1 + 2 = 6
- Solve 2 questions of the 0^th type and 2 questions of the 1^st type: 1 + 1 + 2 + 2 = 6
- Solve 3 questions of the 0^th type and 1 question of the 2^nd type: 1 + 1 + 1 + 3 = 6
- Solve 1 question of the 0^th type, 1 question of the 1^st type and 1 question of the 2^nd type: 1 + 2 + 3 = 6
- Solve 3 questions of the 1^st type: 2 + 2 + 2 = 6
- Solve 2 questions of the 2^nd type: 3 + 3 = 6

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(n) — Memory footprint corresponds to auxiliary storage for DP Table / Array.

## Pattern
**Dynamic Programming**

## Topics
- Dynamic Programming
- Memoization
- State Transition

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
from typing import List

class Solution:
    def waysToReachTarget(self, target: int, types: List[List[int]]) -> int:
        MOD = 10**9 + 7
        dp = [0] * (target + 1)
        dp[0] = 1
        for count, marks in types:
            new = [0] * (target + 1)
            for s in range(target + 1):
                if dp[s] == 0:
                    continue
                for j in range(count + 1):
                    t = s + j * marks
                    if t > target:
                        break
                    new[t] = (new[t] + dp[s]) % MOD
            dp = new
        return dp[target]
```

## Why This Works
By utilizing **Dynamic Programming**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Incorrect base case initialization.
2. Flawed state transition equation.
3. Storing unnecessary state leading to Memory Limit Exceeded (MLE).

## Interview Notes
- **Tests:** Subproblem decomposition, state transition logic, and space optimization.
- **Follow-up:** Can space complexity be reduced from $O(n^2)$ to $O(n)$ or $O(1)$?

## Related Problems
- [1269. Number of Ways to Stay in the Same Place After Some Steps](../../1001-1500/1269-number-of-ways-to-stay-in-the-same-place-after-some-steps/)
- [1411. Number of Ways to Paint N × 3 Grid](../../1001-1500/1411-number-of-ways-to-paint-n-3-grid/)
- [1434. Number of Ways to Wear Different Hats to Each Other](../../1001-1500/1434-number-of-ways-to-wear-different-hats-to-each-other/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/number-of-ways-to-earn-points/)
