# LeetCode 2937: Make Three Strings Equal

**LeetCode Problem #2937 — Make Three Strings Equal**
Solve LeetCode Make Three Strings Equal using JavaScript and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Make Three Strings Equal |
| LeetCode | #2937 |
| Difficulty | Easy |
| Language | JavaScript |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given three strings: `s1`, `s2`, and `s3`. In one operation you can choose one of these strings and delete its **rightmost** character. Note that you **cannot** completely empty a string.

Return the *minimum number of operations* required to make the strings equal*. *If it is impossible to make them equal, return `-1`.

## Constraints
- `1 <= s1.length, s2.length, s3.length <= 100`
- `s1`, ` s2 ` and ` s3 ` consist only of lowercase English letters.

## Examples
### Example 1
- **Input:** `s1 = "abc", s2 = "abb", s3 = "ab"`
- **Output:** `2`

### Example 2
- **Input:** `s1 = "dac", s2 = "bac", s3 = "cac"`
- **Output:** `-1`
- **Explanation:** Since the first letters of `s1` and `s2` differ, they cannot be made equal.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Make Three Strings Equal**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s1 = "abc", s2 = "abb", s3 = "ab"`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `2`.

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
var findMinimumOperations = function(s1, s2, s3) {
    let i = 0;

    while (
        i < s1.length &&
        i < s2.length &&
        i < s3.length &&
        s1[i] === s2[i] &&
        s2[i] === s3[i]
    ) {
        i++;
    }

    if (i === 0) {
        return -1;
    }

    return (s1.length - i) +
           (s2.length - i) +
           (s3.length - i);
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
- [1247. Minimum Swaps to Make Strings Equal](../../1001-1500/1247-minimum-swaps-to-make-strings-equal/)
- [1790. Check if One String Swap Can Make Strings Equal](../../1501-2000/1790-check-if-one-string-swap-can-make-strings-equal/)
- [1897. Redistribute Characters to Make All Strings Equal](../../1501-2000/1897-redistribute-characters-to-make-all-strings-equal/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/make-three-strings-equal/)
