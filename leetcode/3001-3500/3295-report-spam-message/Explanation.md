# LeetCode 3295: Report Spam Message

**LeetCode Problem #3295 — Report Spam Message**
Solve LeetCode Report Spam Message using JavaScript and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Report Spam Message |
| LeetCode | #3295 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an array of strings `message` and an array of strings `bannedWords`.

An array of words is considered **spam** if there are **at least** two words in it that exactly match any word in `bannedWords`.

Return `true` if the array `message` is spam, and `false` otherwise.

## Constraints
- `1 <= message.length, bannedWords.length <= 10^5`
- `1 <= message[i].length, bannedWords[i].length <= 15`
- `message[i]` and `bannedWords[i]` consist only of lowercase English letters.

## Examples
### Example 1
- **Input:** `message = ["hello","world","leetcode"], bannedWords = ["world","hello"]`
- **Output:** `true`
- **Explanation:** The words `"hello"` and `"world"` from the `message` array both appear in the `bannedWords` array.

### Example 2
- **Input:** `message = ["hello","programming","fun"], bannedWords = ["world","programming","leetcode"]`
- **Output:** `false`
- **Explanation:** Only one word from the `message` array (`"programming"`) appears in the `bannedWords` array.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Report Spam Message**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `message = ["hello","world","leetcode"], bannedWords = ["world","hello"]`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `true`.
4. **Verification:** The words `"hello"` and `"world"` from the `message` array both appear in the `bannedWords` array.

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
var reportSpam = function(message, bannedWords) {
    const bannedSet = new Set(bannedWords);
    let count = 0;

    for (const word of message) {
        if (bannedSet.has(word)) {
            count++;

            if (count >= 2) {
                return true;
            }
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
- [1731. The Number of Employees Which Report to Each Employee](../../1501-2000/1731-the-number-of-employees-which-report-to-each-employee/)
- [2477. Minimum Fuel Cost to Report to the Capital](../../2001-2500/2477-minimum-fuel-cost-to-report-to-the-capital/)
- [2325. Decode the Message](../../2001-2500/2325-decode-the-message/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/report-spam-message/)
