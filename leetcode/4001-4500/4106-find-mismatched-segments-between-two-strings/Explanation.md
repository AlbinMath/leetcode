# LeetCode 4106: Find Mismatched Segments Between Two Strings

**LeetCode Problem #4106 — Find Mismatched Segments Between Two Strings**
Solve LeetCode Find Mismatched Segments Between Two Strings using JavaScript and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Find Mismatched Segments Between Two Strings |
| LeetCode | #4106 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given two strings `s1` and `s2` of the same length.

A **mismatched segment** is a **maximal contiguous** range of indices where the characters of `s1` and `s2` differ at every index.

Return a 2D array containing `[sub1, sub2]` for each mismatched segment, where `sub1` and `sub2` are the corresponding ** substrings ** from `s1` and `s2`, respectively. Return the segments in **increasing** order of their starting indices. If there are no mismatched segments, return an empty array.

## Constraints
- `1 <= s1.length == s2.length <= 100`
- `s1` and `s2` consist of lowercase English letters.

## Examples
### Example 1
- **Input:** `s1 = "earth", s2 = "empty"`
- **Output:** `[["ar","mp"],["h","y"]]`
- **Explanation:** The characters at indices 1 and 2 differ, forming the mismatched segment `["ar","mp"]`. 
 The characters at index 4 differ, forming the mismatched segment `["h","y"]`.

### Example 2
- **Input:** `s1 = "action", s2 = "nation"`
- **Output:** `[["ac","na"]]`
- **Explanation:** The characters at indices 0 and 1 differ, forming the mismatched segment `["ac","na"]`. All remaining characters are equal in both strings.

### Example 3
- **Input:** `s1 = "hot", s2 = "hot"`
- **Output:** `[]`
- **Explanation:** The two strings are identical, so there are no mismatched segments.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Find Mismatched Segments Between Two Strings**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s1 = "earth", s2 = "empty"`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `[["ar","mp"],["h","y"]]`.
4. **Verification:** The characters at indices 1 and 2 differ, forming the mismatched segment `["ar","mp"]`. 
 The characters at index 4 differ, forming the mismatched segment `["h","y"]`.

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
var findMismatchedSegments = function(s1, s2) {
    const res = [];
    const n = s1.length;
    let i = 0;
    while (i < n) {
        if (s1[i] !== s2[i]) {
            let j = i;
            while (j < n && s1[j] !== s2[j]) {
                j++;
            }
            res.push([s1.slice(i, j), s2.slice(i, j)]);
            i = j;
        } else {
            i++;
        }
    }
    return res;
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
- [1385. Find the Distance Value Between Two Arrays](../../1001-1500/1385-find-the-distance-value-between-two-arrays/)
- [2956. Find Common Elements Between Two Arrays](../../2501-3000/2956-find-common-elements-between-two-arrays/)
- [3146. Permutation Difference between Two Strings](../../3001-3500/3146-permutation-difference-between-two-strings/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/find-mismatched-segments-between-two-strings/)
