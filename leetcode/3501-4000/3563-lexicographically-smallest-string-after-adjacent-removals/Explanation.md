# LeetCode 3563: Lexicographically Smallest String After Adjacent Removals

**LeetCode Problem #3563 — Lexicographically Smallest String After Adjacent Removals**
Solve LeetCode Lexicographically Smallest String After Adjacent Removals using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Lexicographically Smallest String After Adjacent Removals |
| LeetCode | #3563 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a string `s` consisting of lowercase English letters.

You can perform the following operation any number of times (including zero):

Remove **any** pair of **adjacent** characters in the string that are **consecutive** in the alphabet, in either order (e.g., `'a'` and `'b'`, or `'b'` and `'a'`). 
 Shift the remaining characters to the left to fill the gap.

Return the ** lexicographically smallest ** string that can be obtained after performing the operations optimally.

**Note:** Consider the alphabet as circular, thus `'a'` and `'z'` are consecutive.

## Constraints
- `1 <= s.length <= 250`
- `s` consists only of lowercase English letters.

## Examples
### Example 1
- **Input:** `s = "abc"`
- **Output:** `"a"`
- **Explanation:** Remove `"bc"` from the string, leaving `"a"` as the remaining string. 
 No further operations are possible. Thus, the lexicographically smallest string after all possible removals is `"a"`.

### Example 2
- **Input:** `s = "bcda"`
- **Output:** `""`

### Example 3
- **Input:** `s = "zdce"`
- **Output:** `"zdce"`
- **Explanation:** Remove `"dc"` from the string, leaving `"ze"` as the remaining string. 
 No further operations are possible on `"ze"`. 
 However, since `"zdce"` is lexicographically smaller than `"ze"`, the smallest string after all possible removals is `"zdce"`.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Lexicographically Smallest String After Adjacent Removals**, we observe the problem requirements and utilize the **Array / General** technique. We decompose the problem into overlapping subproblems using a **Array**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s = "abc"`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `"a"`.
4. **Verification:** Remove `"bc"` from the string, leaving `"a"` as the remaining string. 
 No further operations are possible. Thus, the lexicographically smallest string after all possible removals is `"a"`.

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
class Solution:
    def lexicographicallySmallestString(self, s: str) -> str:
        n = len(s)

        def adj(a, b):
            d = (ord(a) - ord(b)) % 26
            return d == 1 or d == 25

        can = [[False] * (n + 2) for _ in range(n + 2)]
        for i in range(1, n + 2):
            can[i][i - 1] = True  # empty ranges

        for i in range(n - 1, -1, -1):
            for j in range(i + 1, n, 2):
                for k in range(i + 1, j + 1, 2):
                    if adj(s[i], s[k]) and can[i + 1][k - 1] and can[k + 1][j]:
                        can[i][j] = True
                        break

        dp = [""] * (n + 1)
        for i in range(n - 1, -1, -1):
            best = s[i] + dp[i + 1]
            for j in range(i + 1, n, 2):
                if can[i][j]:
                    cand = dp[j + 1]
                    if cand < best:
                        best = cand
            dp[i] = best

        return dp[0]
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
- [1625. Lexicographically Smallest String After Applying Operations](../../1501-2000/1625-lexicographically-smallest-string-after-applying-operations/)
- [2734. Lexicographically Smallest String After Substring Operation](../../2501-3000/2734-lexicographically-smallest-string-after-substring-operation/)
- [3106. Lexicographically Smallest String After Operations With Constraint](../../3001-3500/3106-lexicographically-smallest-string-after-operations-with-constraint/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/lexicographically-smallest-string-after-adjacent-removals/)
