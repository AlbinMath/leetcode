# LeetCode 3210: Find the Encrypted String

**LeetCode Problem #3210 — Find the Encrypted String**
Solve LeetCode Find the Encrypted String using JavaScript and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Find the Encrypted String |
| LeetCode | #3210 |
| Difficulty | Easy |
| Language | JavaScript |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a string `s` and an integer `k`. Encrypt the string using the following algorithm:

For each character `c` in `s`, replace `c` with the `k^th` character after `c` in the string (in a cyclic manner).

Return the *encrypted string*.

## Constraints
- `1 <= s.length <= 100`
- `1 <= k <= 10^4`
- `s` consists only of lowercase English letters.

## Examples
### Example 1
- **Input:** `s = "dart", k = 3`
- **Output:** `"tdar"`
- **Explanation:** For `i = 0`, the 3^rd character after `'d'` is `'t'`. 
 For `i = 1`, the 3^rd character after `'a'` is `'d'`. 
 For `i = 2`, the 3^rd character after `'r'` is `'a'`. 
 For `i = 3`, the 3^rd character after `'t'` is `'r'`.

### Example 2
- **Input:** `s = "aaa", k = 1`
- **Output:** `"aaa"`
- **Explanation:** As all the characters are the same, the encrypted string will also be the same.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Find the Encrypted String**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s = "dart", k = 3`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `"tdar"`.
4. **Verification:** For `i = 0`, the 3^rd character after `'d'` is `'t'`. 
 For `i = 1`, the 3^rd character after `'a'` is `'d'`. 
 For `i = 2`, the 3^rd character after `'r'` is `'a'`. 
 For `i = 3`, the 3^rd character after `'t'` is `'r'`.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Array.

## Pattern
**Array / General**

## Topics
- Array

## Language
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var getEncryptedString = function(s, k) {
    let result = "";
    const n = s.length;

    for (let i = 0; i < n; i++) {
        const newIndex = (i + k) % n;
        result += s[newIndex];
    }

    return result;
};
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
- [3079. Find the Sum of Encrypted Integers](../../3001-3500/3079-find-the-sum-of-encrypted-integers/)
- [28. Find the Index of the First Occurrence in a String](../../0001-0500/0028-find-the-index-of-the-first-occurrence-in-a-string/)
- [438. Find All Anagrams in a String](../../0001-0500/0438-find-all-anagrams-in-a-string/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/find-the-encrypted-string/)
