# LeetCode 3083: Existence of a Substring in a String and Its Reverse

**LeetCode Problem #3083 — Existence of a Substring in a String and Its Reverse**
Solve LeetCode Existence of a Substring in a String and Its Reverse using JavaScript and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Existence of a Substring in a String and Its Reverse |
| LeetCode | #3083 |
| Difficulty | Easy |
| Language | JavaScript |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
Given a** **string `s`, find any substring of length `2` which is also present in the reverse of `s`.

Return `true`* if such a substring exists, and *`false`* otherwise.*

## Constraints
- `1 <= s.length <= 100`
- `s` consists only of lowercase English letters.

## Examples
### Example 1
- **Input:** `s = "leetcode"`
- **Output:** `true`
- **Explanation:** Substring `"ee"` is of length `2` which is also present in `reverse(s) == "edocteel"`.

### Example 2
- **Input:** `s = "abcba"`
- **Output:** `true`
- **Explanation:** All of the substrings of length `2` `"ab"`, `"bc"`, `"cb"`, `"ba"` are also present in `reverse(s) == "abcba"`.

### Example 3
- **Input:** `s = "abcd"`
- **Output:** `false`
- **Explanation:** There is no substring of length `2` in `s`, which is also present in the reverse of `s`.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Existence of a Substring in a String and Its Reverse**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s = "leetcode"`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `true`.
4. **Verification:** Substring `"ee"` is of length `2` which is also present in `reverse(s) == "edocteel"`.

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
var isSubstringPresent = function(s) {
    const reversed = s.split("").reverse().join("");

    const seen = new Set();

    for (let i = 0; i < reversed.length - 1; i++) {
        seen.add(reversed.substring(i, i + 2));
    }

    for (let i = 0; i < s.length - 1; i++) {
        const sub = s.substring(i, i + 2);

        if (seen.has(sub)) {
            return true;
        }
    }

    return false;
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
- [1234. Replace the Substring for Balanced String](../../1001-1500/1234-replace-the-substring-for-balanced-string/)
- [1585. Check If String Is Transformable With Substring Sort Operations](../../1501-2000/1585-check-if-string-is-transformable-with-substring-sort-operations/)
- [2609. Find the Longest Balanced Substring of a Binary String](../../2501-3000/2609-find-the-longest-balanced-substring-of-a-binary-string/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/existence-of-a-substring-in-a-string-and-its-reverse/)
