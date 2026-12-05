# LeetCode 3983: Subsequence After One Replacement

**LeetCode Problem #3983 — Subsequence After One Replacement**
Solve LeetCode Subsequence After One Replacement using Python and Dynamic Programming. This solution finds the optimal result using Memoization & State Transition in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Subsequence After One Replacement |
| LeetCode | #3983 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | Memoization & State Transition |
| Data Structure | DP Table / Array |
| Pattern | Dynamic Programming |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given two strings `s` and `t` consisting of lowercase English letters.

You may choose **at most** one index in `s` and replace the character at that index with any lowercase English letter.

Return `true` if it is possible to make `s` a subsequence of `t`; otherwise, return `false`.

## Constraints
- `1 <= s.length, t.length <= 10^5`
- `s` and `t` consist only of lowercase English letters.

## Examples
### Example 1
- **Input:** `s = "cat", t = "chat"`
- **Output:** `true`
- **Explanation:** Replace `s[1]` from `'a'` to `'h'`. The resulting string is `"cht"`. 
 `"cht"` is a subsequence of `"chat"` because we can match `'c'`, `'h'`, and `'t'` in order.

### Example 2
- **Input:** `s = "plane", t = "apple"`
- **Output:** `false`
- **Explanation:** The characters `'p'`, `'l'`, and `'e'` can be matched in `t`, but the remaining characters cannot be matched while preserving the required order. 
 Even after replacing any one character in `s`, it is impossible to make `s` a subsequence of `t`.

## Key Insight
Break down the main problem into overlapping subproblems, storing optimal intermediate states in a DP table or memoization array to avoid re-computation.

## Approach
To solve **Subsequence After One Replacement**, we observe the problem requirements and utilize the **Dynamic Programming** technique. We decompose the problem into overlapping subproblems using a **DP Table / Array**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s = "cat", t = "chat"`.
2. **Processing Steps:** We apply **Memoization & State Transition** using our **DP Table / Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `true`.
4. **Verification:** Replace `s[1]` from `'a'` to `'h'`. The resulting string is `"cht"`. 
 `"cht"` is a subsequence of `"chat"` because we can match `'c'`, `'h'`, and `'t'` in order.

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
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        INF = float('inf')

        pre = [INF] * (n + 1)
        pre[0] = 0
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            j += 1
            pre[i + 1] = j

        if pre[n] != INF:
            return True

        suf = [-INF] * (n + 1)
        suf[n] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suf[i] = j
            j -= 1

        for i in range(n):
            if pre[i] != INF and suf[i + 1] != -INF and pre[i] < suf[i + 1]:
                return True
        return False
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
- [3732. Maximum Product of Three Elements After One Replacement](../../3501-4000/3732-maximum-product-of-three-elements-after-one-replacement/)
- [4066. Maximum Equal Adjacent Pairs After at Most One Replacement](../../4001-4500/4066-maximum-equal-adjacent-pairs-after-at-most-one-replacement/)
- [3472. Longest Palindromic Subsequence After at Most K Operations](../../3001-3500/3472-longest-palindromic-subsequence-after-at-most-k-operations/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/subsequence-after-one-replacement/)
