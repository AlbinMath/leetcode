# LeetCode 3146: Permutation Difference between Two Strings

**LeetCode Problem #3146 — Permutation Difference between Two Strings**
Solve LeetCode Permutation Difference between Two Strings using JavaScript and Backtracking. This solution finds the optimal result using Backtracking Recursive Search in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Permutation Difference between Two Strings |
| LeetCode | #3146 |
| Difficulty | Easy |
| Language | JavaScript |
| Algorithm | Backtracking Recursive Search |
| Data Structure | Recursion Tree |
| Pattern | Backtracking |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given two strings `s` and `t` such that every character occurs **at most** once in `s` and `t` is a **permutation** of `s`.

The **permutation difference** between `s` and `t` is defined as the **sum** of the **absolute difference** between the index of the occurrence of each character in `s` and the index of the occurrence of the same character in `t`.

Return the **permutation difference** between `s` and `t`.

## Constraints
- `1 <= s.length <= 26`
- Each character occurs at most once in `s`.
- `t` is a permutation of `s`.
- `s` consists only of lowercase English letters.

## Examples
### Example 1
- **Input:** `s = "abc", t = "bac"`
- **Output:** `2`
- **Explanation:** For `s = "abc"` and `t = "bac"`, the permutation difference of `s` and `t` is equal to the sum of: 

 
 The absolute difference between the index of the occurrence of `"a"` in `s` and the index of the occurrence of `"a"` in `t`. 
 The absolute difference between the index of the occurrence of `"b"` in `s` and the index of the occurrence of `"b"` in `t`. 
 The absolute difference between the index of the occurrence of `"c"` in `s` and the index of the occurrence of `"c"` in `t`. 
 

 That is, the permutation difference between `s` and `t` is equal to `|0 - 1| + |1 - 0| + |2 - 2| = 2`.

### Example 2
- **Input:** `s = "abcde", t = "edbac"`
- **Output:** `12`
- **Explanation:** The permutation difference between `s` and `t` is equal to `|0 - 3| + |1 - 2| + |2 - 4| + |3 - 1| + |4 - 0| = 12`.

## Key Insight
Leverage **Backtracking** with **Recursion Tree** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Permutation Difference between Two Strings**, we observe the problem requirements and utilize the **Backtracking** technique. By maintaining a **Recursion Tree**, we can store elements and their corresponding indices or frequencies. This allows us to look up complements or past values in $O(1)$ time instead of scanning through nested iterations.

## Algorithm
1. Initialize a **Recursion Tree** to record observed values and indices.
2. Iterate through elements, querying the hash map for complementary conditions.
3. Insert the current element into the hash map if no match is found.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s = "abc", t = "bac"`.
2. **Processing Steps:** We apply **Backtracking Recursive Search** using our **Recursion Tree**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `2`.
4. **Verification:** For `s = "abc"` and `t = "bac"`, the permutation difference of `s` and `t` is equal to the sum of: 

 
 The absolute difference between the index of the occurrence of `"a"` in `s` and the index of the occurrence of `"a"` in `t`. 
 The absolute difference between the index of the occurrence of `"b"` in `s` and the index of the occurrence of `"b"` in `t`. 
 The absolute difference between the index of the occurrence of `"c"` in `s` and the index of the occurrence of `"c"` in `t`. 
 

 That is, the permutation difference between `s` and `t` is equal to `|0 - 1| + |1 - 0| + |2 - 2| = 2`.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Recursion Tree.

## Pattern
**Backtracking**

## Topics
- Backtracking
- Recursion

## Language
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var findPermutationDifference = function(s, t) {
    const map = new Map();

    for (let i = 0; i < s.length; i++) {
        map.set(s[i], i);
    }

    let difference = 0;

    for (let i = 0; i < t.length; i++) {
        const originalIndex = map.get(t[i]);

        difference += Math.abs(originalIndex - i);
    }

    return difference;
};
```

## Why This Works
By utilizing **Backtracking**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [1913. Maximum Product Difference Between Two Pairs](../../1501-2000/1913-maximum-product-difference-between-two-pairs/)
- [3361. Shift Distance Between Two Strings](../../3001-3500/3361-shift-distance-between-two-strings/)
- [3880. Minimum Absolute Difference Between Two Values](../../3501-4000/3880-minimum-absolute-difference-between-two-values/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/permutation-difference-between-two-strings/)
