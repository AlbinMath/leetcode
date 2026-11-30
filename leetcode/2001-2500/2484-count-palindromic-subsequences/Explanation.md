# LeetCode 2484: Count Palindromic Subsequences

**LeetCode Problem #2484 — Count Palindromic Subsequences**
Solve LeetCode Count Palindromic Subsequences using Python and Dynamic Programming. This solution finds the optimal result using Memoization & State Transition in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count Palindromic Subsequences |
| LeetCode | #2484 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | Memoization & State Transition |
| Data Structure | DP Table / Array |
| Pattern | Dynamic Programming |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
Given a string of digits `s`, return *the number of **palindromic subsequences** of* `s`* having length *`5`. Since the answer may be very large, return it **modulo** `10^9 + 7`.

**Note:**

A string is **palindromic** if it reads the same forward and backward. 
 A **subsequence** is a string that can be derived from another string by deleting some or no characters without changing the order of the remaining characters.

## Constraints
- `1 <= s.length <= 10^4`
- `s` consists of digits.

## Examples
### Example 1
- **Input:** `s = "103301"`
- **Output:** `2`
- **Explanation:** There are 6 possible subsequences of length 5: "10330","10331","10301","10301","13301","03301". 
Two of them (both equal to "10301") are palindromic.

### Example 2
- **Input:** `s = "0000000"`
- **Output:** `21`
- **Explanation:** All 21 subsequences are "00000", which is palindromic.

### Example 3
- **Input:** `s = "9999900000"`
- **Output:** `2`
- **Explanation:** The only two palindromic subsequences are "99999" and "00000".

## Key Insight
Break down the main problem into overlapping subproblems, storing optimal intermediate states in a DP table or memoization array to avoid re-computation.

## Approach
To solve **Count Palindromic Subsequences**, we observe the problem requirements and utilize the **Dynamic Programming** technique. We decompose the problem into overlapping subproblems using a **DP Table / Array**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s = "103301"`.
2. **Processing Steps:** We apply **Memoization & State Transition** using our **DP Table / Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `2`.
4. **Verification:** There are 6 possible subsequences of length 5: "10330","10331","10301","10301","13301","03301". 
Two of them (both equal to "10301") are palindromic.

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
    def countPalindromes(self, s: str) -> int:
        MOD = 10**9 + 7
        d = [int(c) for c in s]
        n = len(d)
        pre = [[0] * 10 for _ in range(10)]
        suf = [[0] * 10 for _ in range(10)]
        cnt_pre = [0] * 10
        cnt_suf = [0] * 10
        for x in reversed(d):
            for b in range(10):
                suf[x][b] += cnt_suf[b]
            cnt_suf[x] += 1
        res = 0
        for x in d:
            cnt_suf[x] -= 1
            for b in range(10):
                suf[x][b] -= cnt_suf[b]
            total = 0
            for a in range(10):
                for b in range(10):
                    total += pre[a][b] * suf[b][a]
            res = (res + total) % MOD
            for a in range(10):
                pre[a][x] += cnt_pre[a]
            cnt_pre[x] += 1
        return res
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
- [730. Count Different Palindromic Subsequences](../../0501-1000/0730-count-different-palindromic-subsequences/)
- [1955. Count Number of Special Subsequences](../../1501-2000/1955-count-number-of-special-subsequences/)
- [2842. Count K-Subsequences of a String With Maximum Beauty](../../2501-3000/2842-count-k-subsequences-of-a-string-with-maximum-beauty/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-palindromic-subsequences/)
