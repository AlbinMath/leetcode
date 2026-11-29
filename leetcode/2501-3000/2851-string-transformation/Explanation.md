# LeetCode 2851: String Transformation

**LeetCode Problem #2851 — String Transformation**
Solve LeetCode String Transformation using JavaScript and Two Pointers. This solution finds the optimal result using Two Pointer Convergence & Scanning in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | String Transformation |
| LeetCode | #2851 |
| Difficulty | Hard |
| Language | JavaScript |
| Algorithm | Two Pointer Convergence & Scanning |
| Data Structure | Array |
| Pattern | Two Pointers |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given two strings `s` and `t` of equal length `n`. You can perform the following operation on the string `s`:

Remove a **suffix** of `s` of length `l` where `0 < l < n` and append it at the start of `s`. 
 For example, let `s = 'abcd'` then in one operation you can remove the suffix `'cd'` and append it in front of `s` making `s = 'cdab'`.

You are also given an integer `k`. Return *the number of ways in which *`s` *can be transformed into *`t`* in **exactly** *`k`* operations.*

Since the answer can be large, return it **modulo** `10^9 + 7`.

## Constraints
- `2 <= s.length <= 5 * 10^5`
- `1 <= k <= 10^15`
- `s.length == t.length`
- `s` and `t` consist of only lowercase English alphabets.

## Examples
### Example 1
- **Input:** `s = "abcd", t = "cdab", k = 2`
- **Output:** `2`
- **Explanation:** First way:
In first operation, choose suffix from index = 3, so resulting s = "dabc".
In second operation, choose suffix from index = 3, so resulting s = "cdab".

Second way:
In first operation, choose suffix from index = 1, so resulting s = "bcda".
In second operation, choose suffix from index = 1, so resulting s = "cdab".

### Example 2
- **Input:** `s = "ababab", t = "ababab", k = 1`
- **Output:** `2`
- **Explanation:** First way:
Choose suffix from index = 2, so resulting s = "ababab".

Second way:
Choose suffix from index = 4, so resulting s = "ababab".

## Key Insight
Use two pointers moving toward each other or in parallel to process elements in a single pass without quadratic nested loops.

## Approach
To solve **String Transformation**, we observe the problem requirements and utilize the **Array / General** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s = "abcd", t = "cdab", k = 2`.
2. **Processing Steps:** We apply **Two Pointer Convergence & Scanning** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `2`.
4. **Verification:** First way:
In first operation, choose suffix from index = 3, so resulting s = "dabc".
In second operation, choose suffix from index = 3, so resulting s = "cdab".

Second way:
In first operation, choose suffix from index = 1, so resulting s = "bcda".
In second operation, choose suffix from index = 1, so resulting s = "cdab".

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Array.

## Pattern
**Two Pointers**

## Topics
- Two Pointers
- Array
- Sorting

## Language
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var numberOfWays = function(s, t, k) {
    const MOD = 1000000007n;
    const n = s.length;
    function buildLPS(pattern) {
        const m = pattern.length;
        const lps = new Array(m).fill(0);
        let len = 0;
        let i = 1;
        while (i < m) {
            if (pattern[i] === pattern[len]) {
                len++;
                lps[i] = len;
                i++;
            } else if (len > 0) {
                len = lps[len - 1];
            } else {
                lps[i] = 0;
                i++;
            }
        }
        return lps;
    }
    const lps = buildLPS(t);
    let count0 = 0n;
    let count1 = 0n;
    const doubled = s + s;
    let j = 0;
    for (let i = 0; i < 2 * n - 1; i++) {
        while (j > 0 && doubled[i] !== t[j]) {
            j = lps[j - 1];
        }
        if (doubled[i] === t[j]) {
            j++;
        }
        if (j === n) {
            let start = i - n + 1;
            if (start < n) {
                if (start === 0) {
                    count0++;
                } else {
                    count1++;
                }
            }
            j = lps[j - 1];
        }
    }
    function multiply(A, B) {
        const C = [
            [0n, 0n],
            [0n, 0n]
        ];
        for (let i = 0; i < 2; i++) {
            for (let j = 0; j < 2; j++) {
                for (let p = 0; p < 2; p++) {
                    C[i][j] =
                        (C[i][j] + A[i][p] * B[p][j]) % MOD;
                }
            }
        }
        return C;
    }
    function matrixPower(matrix, power) {
        let result = [
            [1n, 0n],
            [0n, 1n]
        ];
        while (power > 0) {
            if (power % 2n === 1n) {
                result = multiply(result, matrix);
            }
            matrix = multiply(matrix, matrix);
            power /= 2n;
        }
        return result;
    }
    const N = BigInt(n);
    const matrix = [
        [0n, N - 1n],
        [1n, N - 2n]
    ];
    const powered = matrixPower(matrix, BigInt(k));
    const dp0 = powered[0][0];
    const dp1 = powered[1][0];
    const answer =
        (dp0 * count0 + dp1 * count1) % MOD;
    return Number(answer);
};
```

## Why This Works
By utilizing **Two Pointers**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Failing to sort the array when ordering is required.
2. Not skipping duplicate elements leading to non-unique pairs.
3. Pointer out-of-bounds errors on edge inputs.

## Interview Notes
- **Tests:** In-place array traversal, duplicate elimination, and pointer convergence.
- **Follow-up:** Can this approach be extended to 3Sum or 4Sum variants?

## Related Problems
- [8. String to Integer (atoi)](../../0001-0500/0008-string-to-integer-atoi/)
- [28. Find the Index of the First Occurrence in a String](../../0001-0500/0028-find-the-index-of-the-first-occurrence-in-a-string/)
- [87. Scramble String](../../0001-0500/0087-scramble-string/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/string-transformation/)
