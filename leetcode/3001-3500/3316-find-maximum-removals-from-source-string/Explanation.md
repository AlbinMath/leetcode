# LeetCode 3316: Find Maximum Removals From Source String

**LeetCode Problem #3316 — Find Maximum Removals From Source String**
Solve LeetCode Find Maximum Removals From Source String using JavaScript and Dynamic Programming. This solution finds the optimal result using Memoization & State Transition in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Find Maximum Removals From Source String |
| LeetCode | #3316 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | Memoization & State Transition |
| Data Structure | DP Table / Array |
| Pattern | Dynamic Programming |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given a string `source` of size `n`, a string `pattern` that is a subsequence of `source`, and a **sorted** integer array `targetIndices` that contains **distinct** numbers in the range `[0, n - 1]`.

We define an **operation** as removing a character at an index `idx` from `source` such that:

`idx` is an element of `targetIndices`. 
 `pattern` remains a subsequence of `source` after removing the character.

Performing an operation **does not** change the indices of the other characters in `source`. For example, if you remove `'c'` from `"acb"`, the character at index 2 would still be `'b'`.

Return the **maximum** number of *operations* that can be performed.

## Constraints
- `1 <= n == source.length <= 3 * 10^3`
- `1 <= pattern.length <= n`
- `1 <= targetIndices.length <= n`
- `targetIndices` is sorted in ascending order.
- The input is generated such that `targetIndices` contains distinct elements in the range `[0, n - 1]`.
- `source` and `pattern` consist only of lowercase English letters.
- The input is generated such that `pattern` appears as a subsequence in `source`.

## Examples
### Example 1
- **Input:** `source = "abbaa", pattern = "aba", targetIndices = [0,1,2]`
- **Output:** `1`
- **Explanation:** We can't remove `source[0]` but we can do either of these two operations: 

 
 Remove `source[1]`, so that `source` becomes `"a_baa"`. 
 Remove `source[2]`, so that `source` becomes `"ab_aa"`.

### Example 2
- **Input:** `source = "bcda", pattern = "d", targetIndices = [0,3]`
- **Output:** `2`
- **Explanation:** We can remove `source[0]` and `source[3]` in two operations.

### Example 3
- **Input:** `source = "dda", pattern = "dda", targetIndices = [0,1,2]`
- **Output:** `0`
- **Explanation:** We can't remove any character from `source`.

### Example 4
- **Input:** `source = "yeyeykyded" , pattern = "yeyyd" , targetIndices = [0,2,3,4]`
- **Output:** `2`
- **Explanation:** We can remove `source[2]` and `source[3]` in two operations.

## Key Insight
Break down the main problem into overlapping subproblems, storing optimal intermediate states in a DP table or memoization array to avoid re-computation.

## Approach
To solve **Find Maximum Removals From Source String**, we observe the problem requirements and utilize the **Array / General** technique. We decompose the problem into overlapping subproblems using a **Array**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `source = "abbaa", pattern = "aba", targetIndices = [0,1,2]`.
2. **Processing Steps:** We apply **Memoization & State Transition** using our **DP Table / Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `1`.
4. **Verification:** We can't remove `source[0]` but we can do either of these two operations: 

 
 Remove `source[1]`, so that `source` becomes `"a_baa"`. 
 Remove `source[2]`, so that `source` becomes `"ab_aa"`.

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
var maxRemovals = function(source, pattern, targetIndices) {
    const n = source.length;
    const m = pattern.length;

    const target = new Set(targetIndices);

    const dp = new Array(m + 1).fill(Infinity);
    dp[0] = 0;

    for (let i = 0; i < n; i++) {
        const cost = target.has(i) ? 1 : 0;

        for (let j = m; j >= 1; j--) {
            if (source[i] === pattern[j - 1]) {
                dp[j] = Math.min(
                    dp[j],
                    dp[j - 1] + cost
                );
            }
        }
    }

    return targetIndices.length - dp[m];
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
- [2744. Find Maximum Number of String Pairs](../../2501-3000/2744-find-maximum-number-of-string-pairs/)
- [3403. Find the Lexicographically Largest String From the Box I](../../3001-3500/3403-find-the-lexicographically-largest-string-from-the-box-i/)
- [1239. Maximum Length of a Concatenated String with Unique Characters](../../1001-1500/1239-maximum-length-of-a-concatenated-string-with-unique-characters/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/find-maximum-removals-from-source-string/)
