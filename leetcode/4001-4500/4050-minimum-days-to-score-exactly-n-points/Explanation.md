# LeetCode 4050: Minimum Days to Score Exactly N Points

**LeetCode Problem #4050 — Minimum Days to Score Exactly N Points**
Solve LeetCode Minimum Days to Score Exactly N Points using JavaScript and Dynamic Programming. This solution finds the optimal result using Memoization & State Transition in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Days to Score Exactly N Points |
| LeetCode | #4050 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | Memoization & State Transition |
| Data Structure | DP Table / Array |
| Pattern | Dynamic Programming |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an integer `n` representing a target score.

Your score starts at 0, and each day you either **earn** points or **skip**.

Points are earned during a streak. On the first day of a streak you earn 1 point, on the second day 2 points, on the third day 3 points, and so on. **Skipping** a day earns **nothing** and **resets** the streak, so the next time you earn points, you start from 1 again.

Return the **minimum** number of days, including any skipped days, needed to reach a score of **exactly** `n`.

## Constraints
- `1 <= n <= 10^5`

## Examples
### Example 1
- **Input:** `n = 2`
- **Output:** `3`
- **Explanation:** ​​​​​​​ 

 
 Day 1: earn 1 point. Score is 1. 
 Day 2: skip, which resets the streak. Earning here would add 2 points and take the score past `n = 2`. 
 Day 3: the streak has reset, so earning gives 1 point. Score is exactly `n = 2` in 3 days.

### Example 2
- **Input:** `n = 9`
- **Output:** `6`
- **Explanation:** ​​​​​​​ 

 
 Days 1 to 3: earn 1, 2, and 3 points. Score is `1 + 2 + 3 = 6`. 
 Day 4: skip, which resets the streak. 
 Days 5 and 6: earn 1 and 2 points. Score is exactly `6 + 1 + 2 = 9` in 6 days.

### Example 3
- **Input:** `n = 12`
- **Output:** `7`
- **Explanation:** ​​​​​​​ 

 
 Days 1 to 3: earn 1, 2, and 3 points. Score is `1 + 2 + 3 = 6`. 
 Day 4: skip, which resets the streak. 
 Days 5 to 7: earn 1, 2, and 3 points. Score is exactly `6 + 1 + 2 + 3 = 12` in 7 days.

## Key Insight
Break down the main problem into overlapping subproblems, storing optimal intermediate states in a DP table or memoization array to avoid re-computation.

## Approach
To solve **Minimum Days to Score Exactly N Points**, we observe the problem requirements and utilize the **Array / General** technique. We decompose the problem into overlapping subproblems using a **Array**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 2`.
2. **Processing Steps:** We apply **Memoization & State Transition** using our **DP Table / Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `3`.
4. **Verification:** ​​​​​​​ 

 
 Day 1: earn 1 point. Score is 1. 
 Day 2: skip, which resets the streak. Earning here would add 2 points and take the score past `n = 2`. 
 Day 3: the streak has reset, so earning gives 1 point. Score is exactly `n = 2` in 3 days.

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
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var minDays = function(n) {
    const dp = new Array(n + 1).fill(Infinity);
    dp[0] = 0;

    for (let k = 1; k * (k + 1) / 2 <= n; k++) {
        const points = k * (k + 1) / 2;
        const cost = k + 1;

        for (let s = points; s <= n; s++) {
            dp[s] = Math.min(
                dp[s],
                dp[s - points] + cost
            );
        }
    }

    return dp[n] - 1;
};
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
- [1553. Minimum Number of Days to Eat N Oranges](../../1501-2000/1553-minimum-number-of-days-to-eat-n-oranges/)
- [1266. Minimum Time Visiting All Points](../../1001-1500/1266-minimum-time-visiting-all-points/)
- [1595. Minimum Cost to Connect Two Groups of Points](../../1501-2000/1595-minimum-cost-to-connect-two-groups-of-points/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-days-to-score-exactly-n-points/)
