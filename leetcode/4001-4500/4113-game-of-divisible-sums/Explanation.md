# LeetCode 4113: Game of Divisible Sums

**LeetCode Problem #4113 — Game of Divisible Sums**
Solve LeetCode Game of Divisible Sums using Python and Dynamic Programming. This solution finds the optimal result using Memoization & State Transition in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Game of Divisible Sums |
| LeetCode | #4113 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | Memoization & State Transition |
| Data Structure | DP Table / Array |
| Pattern | Dynamic Programming |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
Alice and Bob are playing a game with an integer array `nums`. Alice goes first.

On each turn, the current player takes and removes either the **leftmost element** or, if at least two elements remain, the **two leftmost elements**.

The **sum** of the elements taken in that turn determines who plays next:

If the sum is divisible by 3, the other player plays next. 
 Otherwise, the same player plays again.

The **score** of a player is the sum of the values of all elements that player takes.

Both players play optimally, with each player trying to **maximize** their own score.

The game ends when all elements have been taken.

Return Alice's score **minus** Bob's score.

## Constraints
- `1 <= nums.length <= 10^5`
- `1 <= nums[i] <= 10^9`

## Examples
### Example 1
- **Input:** `nums = [3,6,4]`
- **Output:** `5`
- **Explanation:** One sequence of optimal turns is as follows: 

 
 Alice takes the two leftmost elements. Their sum is `3 + 6 = 9`, which is divisible by 3, so Bob plays next. Alice's score is now 9, and the remaining array is `[4]`. 
 Bob takes the only remaining element. His score is 4, and the game ends. 
 

 Alice's score minus Bob's score is `9 - 4 = 5`, so the answer is 5.

### Example 2
- **Input:** `nums = [6,1,2,1,2]`
- **Output:** `12`
- **Explanation:** One sequence of optimal turns is as follows: 

 
 Alice takes the two leftmost elements. Their sum is `6 + 1 = 7`, which is not divisible by 3, so Alice plays again. Her score is now 7, and the remaining array is `[2, 1, 2]`. 
 Alice takes the leftmost element. Its value is 2, which is not divisible by 3, so Alice plays again. Her score is now `7 + 2 = 9`, and the remaining array is `[1, 2]`. 
 Alice takes both remaining elements. Her score is now `9 + 1 + 2 = 12`, and the game ends. 
 

 Bob takes no elements, so his score is 0. Alice's score minus Bob's score is `12 - 0 = 12`, so the answer is 12.

### Example 3
- **Input:** `nums = [3,3,4,5]`
- **Output:** `-3`
- **Explanation:** One sequence of optimal turns is as follows: 

 
 Alice takes the two leftmost elements. Their sum is `3 + 3 = 6`, which is divisible by 3, so Bob plays next. Alice's score is now 6, and the remaining array is `[4, 5]`. 
 Bob takes both remaining elements. His score is `4 + 5 = 9`, and the game ends. 
 

 Alice's score minus Bob's score is `6 - 9 = -3`, so the answer is -3.

## Key Insight
Break down the main problem into overlapping subproblems, storing optimal intermediate states in a DP table or memoization array to avoid re-computation.

## Approach
To solve **Game of Divisible Sums**, we observe the problem requirements and utilize the **Array / General** technique. We decompose the problem into overlapping subproblems using a **Array**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [3,6,4]`.
2. **Processing Steps:** We apply **Memoization & State Transition** using our **DP Table / Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `5`.
4. **Verification:** One sequence of optimal turns is as follows: 

 
 Alice takes the two leftmost elements. Their sum is `3 + 6 = 9`, which is divisible by 3, so Bob plays next. Alice's score is now 9, and the remaining array is `[4]`. 
 Bob takes the only remaining element. His score is 4, and the game ends. 
 

 Alice's score minus Bob's score is `9 - 4 = 5`, so the answer is 5.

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
class Solution:
    def maxDifference(self, nums: list[int]) -> int:
        n = len(nums)
        dp1 = 0  # dp[i + 1]
        dp2 = 0  # dp[i + 2]
        
        for i in range(n - 1, -1, -1):
            x = nums[i]
            best = x - dp1 if x % 3 == 0 else x + dp1
            
            if i + 1 < n:
                s = x + nums[i + 1]
                cand = s - dp2 if s % 3 == 0 else s + dp2
                if cand > best:
                    best = cand
                    
            dp2 = dp1
            dp1 = best
            
        return dp1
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
- [3984. Divisible Game](../../3501-4000/3984-divisible-game/)
- [974. Subarray Sums Divisible by K](../../0501-1000/0974-subarray-sums-divisible-by-k/)
- [2894. Divisible and Non-divisible Sums Difference](../../2501-3000/2894-divisible-and-non-divisible-sums-difference/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/game-of-divisible-sums/)
