# LeetCode 3136: Valid Word

**LeetCode Problem #3136 — Valid Word**
Solve LeetCode Valid Word using JavaScript and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Valid Word |
| LeetCode | #3136 |
| Difficulty | Easy |
| Language | JavaScript |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
A word is considered **valid** if:

It contains a **minimum** of 3 characters. 
 It contains only digits (0-9), and English letters (uppercase and lowercase). 
 It includes **at least** one **vowel**. 
 It includes **at least** one **consonant**.

You are given a string `word`.

Return `true` if `word` is valid, otherwise, return `false`.

**Notes:**

`'a'`, `'e'`, `'i'`, `'o'`, `'u'`, and their uppercases are **vowels**. 
 A **consonant** is an English letter that is not a vowel.

## Constraints
- `1 <= word.length <= 20`
- `word` consists of English uppercase and lowercase letters, digits, `'@'`, `'#'`, and `'$'`.

## Examples
### Example 1
- **Input:** `word = "234Adas"`
- **Output:** `true`
- **Explanation:** This word satisfies the conditions.

### Example 2
- **Input:** `word = "b3"`
- **Output:** `false`
- **Explanation:** The length of this word is fewer than 3, and does not have a vowel.

### Example 3
- **Input:** `word = "a3$e"`
- **Output:** `false`
- **Explanation:** This word contains a `'$'` character and does not have a consonant.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Valid Word**, we observe the problem requirements and utilize the **Array / General** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `word = "234Adas"`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `true`.
4. **Verification:** This word satisfies the conditions.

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
var isValid = function(word) {
    if (word.length < 3) {
        return false;
    }

    let hasVowel = false;
    let hasConsonant = false;

    for (const ch of word) {
        const isLetter = /^[a-zA-Z]$/.test(ch);
        const isDigit = /^[0-9]$/.test(ch);
        if (!isLetter && !isDigit) {
            return false;
        }

        if (isLetter) {
            const lower = ch.toLowerCase();

            if ("aeiou".includes(lower)) {
                hasVowel = true;
            } else {
                hasConsonant = true;
            }
        }
    }

    return hasVowel && hasConsonant;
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
- [1003. Check If Word Is Valid After Substitutions](../../1001-1500/1003-check-if-word-is-valid-after-substitutions/)
- [3926. Count Valid Word Occurrences](../../3501-4000/3926-count-valid-word-occurrences/)
- [20. Valid Parentheses](../../0001-0500/0020-valid-parentheses/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/valid-word/)
