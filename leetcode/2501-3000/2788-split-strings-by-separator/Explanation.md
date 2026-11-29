# LeetCode 2788: Split Strings by Separator

**LeetCode Problem #2788 — Split Strings by Separator**
Solve LeetCode Split Strings by Separator using JavaScript and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Split Strings by Separator |
| LeetCode | #2788 |
| Difficulty | Easy |
| Language | JavaScript |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
Given an array of strings `words` and a character `separator`, **split** each string in `words` by `separator`.

Return *an array of strings containing the new strings formed after the splits, **excluding empty strings**.*

**Notes**

`separator` is used to determine where the split should occur, but it is not included as part of the resulting strings. 
 A split may result in more than two strings. 
 The resulting strings must maintain the same order as they were initially given.

## Constraints
- `1 <= words.length <= 100`
- `1 <= words[i].length <= 20`
- characters in `words[i]` are either lowercase English letters or characters from the string `".,|$#@"` (excluding the quotes)
- `separator` is a character from the string `".,|$#@"` (excluding the quotes)

## Examples
### Example 1
- **Input:** `words = ["one.two.three","four.five","six"], separator = "."`
- **Output:** `["one","two","three","four","five","six"]`
- **Explanation:** In this example we split as follows:

"one.two.three" splits into "one", "two", "three"
"four.five" splits into "four", "five"
"six" splits into "six" 

Hence, the resulting array is ["one","two","three","four","five","six"].

### Example 2
- **Input:** `words = ["$easy$","$problem$"], separator = "$"`
- **Output:** `["easy","problem"]`
- **Explanation:** In this example we split as follows: 

"$easy$" splits into "easy" (excluding empty strings)
"$problem$" splits into "problem" (excluding empty strings)

Hence, the resulting array is ["easy","problem"].

### Example 3
- **Input:** `words = ["|||"], separator = "|"`
- **Output:** `[]`
- **Explanation:** In this example the resulting split of "|||" will contain only empty strings, so we return an empty array [].

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Split Strings by Separator**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `words = ["one.two.three","four.five","six"], separator = "."`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `["one","two","three","four","five","six"]`.
4. **Verification:** In this example we split as follows:

"one.two.three" splits into "one", "two", "three"
"four.five" splits into "four", "five"
"six" splits into "six" 

Hence, the resulting array is ["one","two","three","four","five","six"].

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
var splitWordsBySeparator = function(words, separator) {
    let result = [];

    for (let word of words) {
        let parts = word.split(separator);

        for (let part of parts) {
            if (part !== "") {
                result.push(part);
            }
        }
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
- [1221. Split a String in Balanced Strings](../../1001-1500/1221-split-a-string-in-balanced-strings/)
- [1616. Split Two Strings to Make Palindrome](../../1501-2000/1616-split-two-strings-to-make-palindrome/)
- [410. Split Array Largest Sum](../../0001-0500/0410-split-array-largest-sum/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/split-strings-by-separator/)
