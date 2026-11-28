# LeetCode 3163: String Compression III

**LeetCode Problem #3163 — String Compression III**
Solve LeetCode String Compression III using JavaScript and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | String Compression III |
| LeetCode | #3163 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
Given a string `word`, compress it using the following algorithm:

Begin with an empty string `comp`. While `word` is **not** empty, use the following operation:

Remove a maximum length prefix of `word` made of a *single character* `c` repeating **at most** 9 times. 
 Append the length of the prefix followed by `c` to `comp`.

Return the string `comp`.

## Constraints
- `1 <= word.length <= 2 * 10^5`
- `word` consists only of lowercase English letters.

## Examples
### Example 1
- **Input:** `word = "abcde"`
- **Output:** `"1a1b1c1d1e"`
- **Explanation:** Initially, `comp = ""`. Apply the operation 5 times, choosing `"a"`, `"b"`, `"c"`, `"d"`, and `"e"` as the prefix in each operation. 

 For each prefix, append `"1"` followed by the character to `comp`.

### Example 2
- **Input:** `word = "aaaaaaaaaaaaaabb"`
- **Output:** `"9a5a2b"`
- **Explanation:** Initially, `comp = ""`. Apply the operation 3 times, choosing `"aaaaaaaaa"`, `"aaaaa"`, and `"bb"` as the prefix in each operation. 

 
 For prefix `"aaaaaaaaa"`, append `"9"` followed by `"a"` to `comp`. 
 For prefix `"aaaaa"`, append `"5"` followed by `"a"` to `comp`. 
 For prefix `"bb"`, append `"2"` followed by `"b"` to `comp`.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **String Compression III**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `word = "abcde"`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `"1a1b1c1d1e"`.
4. **Verification:** Initially, `comp = ""`. Apply the operation 5 times, choosing `"a"`, `"b"`, `"c"`, `"d"`, and `"e"` as the prefix in each operation. 

 For each prefix, append `"1"` followed by the character to `comp`.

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
var compressedString = function(word) {
    let comp = "";
    let i = 0;

    while (i < word.length) {
        let count = 0;
        const ch = word[i];

        while (
            i < word.length &&
            word[i] === ch &&
            count < 9
        ) {
            count++;
            i++;
        }

        comp += count + ch;
    }

    return comp;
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
- [443. String Compression](../../0001-0500/0443-string-compression/)
- [1531. String Compression II](../../1501-2000/1531-string-compression-ii/)
- [8. String to Integer (atoi)](../../0001-0500/0008-string-to-integer-atoi/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/string-compression-iii/)
