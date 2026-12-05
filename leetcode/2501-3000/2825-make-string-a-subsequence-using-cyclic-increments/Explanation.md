# LeetCode 2825: Make String a Subsequence Using Cyclic Increments

**LeetCode Problem #2825 — Make String a Subsequence Using Cyclic Increments**
Solve LeetCode Make String a Subsequence Using Cyclic Increments using JavaScript and Dynamic Programming. This solution finds the optimal result using Memoization & State Transition in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Make String a Subsequence Using Cyclic Increments |
| LeetCode | #2825 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | Memoization & State Transition |
| Data Structure | DP Table / Array |
| Pattern | Dynamic Programming |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given two **0-indexed** strings `str1` and `str2`.

In an operation, you select a **set** of indices in `str1`, and for each index `i` in the set, increment `str1[i]` to the next character **cyclically**. That is `'a'` becomes `'b'`, `'b'` becomes `'c'`, and so on, and `'z'` becomes `'a'`.

Return `true` *if it is possible to make *`str2` *a subsequence of *`str1` *by performing the operation **at most once***, *and* `false` *otherwise*.

**Note:** A subsequence of a string is a new string that is formed from the original string by deleting some (possibly none) of the characters without disturbing the relative positions of the remaining characters.

## Constraints
- `1 <= str1.length <= 10^5`
- `1 <= str2.length <= 10^5`
- `str1` and `str2` consist of only lowercase English letters.

## Examples
### Example 1
- **Input:** `str1 = "abc", str2 = "ad"`
- **Output:** `true`
- **Explanation:** Select index 2 in str1.
Increment str1[2] to become 'd'. 
Hence, str1 becomes "abd" and str2 is now a subsequence. Therefore, true is returned.

### Example 2
- **Input:** `str1 = "zc", str2 = "ad"`
- **Output:** `true`
- **Explanation:** Select indices 0 and 1 in str1. 
Increment str1[0] to become 'a'. 
Increment str1[1] to become 'd'. 
Hence, str1 becomes "ad" and str2 is now a subsequence. Therefore, true is returned.

### Example 3
- **Input:** `str1 = "ab", str2 = "d"`
- **Output:** `false`
- **Explanation:** In this example, it can be shown that it is impossible to make str2 a subsequence of str1 using the operation at most once. 
Therefore, false is returned.

## Key Insight
Break down the main problem into overlapping subproblems, storing optimal intermediate states in a DP table or memoization array to avoid re-computation.

## Approach
To solve **Make String a Subsequence Using Cyclic Increments**, we observe the problem requirements and utilize the **Dynamic Programming** technique. We decompose the problem into overlapping subproblems using a **DP Table / Array**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `str1 = "abc", str2 = "ad"`.
2. **Processing Steps:** We apply **Memoization & State Transition** using our **DP Table / Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `true`.
4. **Verification:** Select index 2 in str1.
Increment str1[2] to become 'd'. 
Hence, str1 becomes "abd" and str2 is now a subsequence. Therefore, true is returned.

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
var canMakeSubsequence = function(str1, str2) {
    let i = 0;
    let j = 0;

    while (i < str1.length && j < str2.length) {
        let next = String.fromCharCode(
            (str1.charCodeAt(i) - 97 + 1) % 26 + 97
        );

        if (str1[i] === str2[j] || next === str2[j]) {
            j++;
        }

        i++;
    }

    return j === str2.length;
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
- [3998. Transform Binary String Using Subsequence Sort](../../3501-4000/3998-transform-binary-string-using-subsequence-sort/)
- [2486. Append Characters to String to Make Subsequence](../../2001-2500/2486-append-characters-to-string-to-make-subsequence/)
- [2434. Using a Robot to Print the Lexicographically Smallest String](../../2001-2500/2434-using-a-robot-to-print-the-lexicographically-smallest-string/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/make-string-a-subsequence-using-cyclic-increments/)
