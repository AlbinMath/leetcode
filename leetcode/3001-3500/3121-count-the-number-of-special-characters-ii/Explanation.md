# LeetCode 3121: Count the Number of Special Characters II

**LeetCode Problem #3121 — Count the Number of Special Characters II**
Solve LeetCode Count the Number of Special Characters II using JavaScript and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count the Number of Special Characters II |
| LeetCode | #3121 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a string `word`. A letter `c` is called **special** if it appears **both** in lowercase and uppercase in `word`, and **every** lowercase occurrence of `c` appears before the **first** uppercase occurrence of `c`.

Return the number of* ***special** letters* *in* *`word`.

## Constraints
- `1 <= word.length <= 2 * 10^5`
- `word` consists of only lowercase and uppercase English letters.

## Examples
### Example 1
- **Input:** `word = "aaAbcBC"`
- **Output:** `3`
- **Explanation:** The special characters are `'a'`, `'b'`, and `'c'`.

### Example 2
- **Input:** `word = "abc"`
- **Output:** `0`
- **Explanation:** There are no special characters in `word`.

### Example 3
- **Input:** `word = "AbBCab"`
- **Output:** `0`
- **Explanation:** There are no special characters in `word`.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Count the Number of Special Characters II**, we observe the problem requirements and utilize the **Array / General** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `word = "aaAbcBC"`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `3`.
4. **Verification:** The special characters are `'a'`, `'b'`, and `'c'`.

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
var numberOfSpecialChars = function(word) {
    const firstUpper = new Array(26).fill(Infinity);
    const lastLower = new Array(26).fill(-1);

    for (let i = 0; i < word.length; i++) {
        const ch = word[i];

        if (ch >= 'a' && ch <= 'z') {
            const index = ch.charCodeAt(0) - 97;
            lastLower[index] = i;
        } else {
            const index = ch.charCodeAt(0) - 65;
            firstUpper[index] = Math.min(firstUpper[index], i);
        }
    }
    let count = 0;

    for (let i = 0; i < 26; i++) {
        if (lastLower[i] !== -1 &&
            firstUpper[i] !== Infinity &&
            lastLower[i] < firstUpper[i]) {
            count++;
        }
    }

    return count;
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
- [3120. Count the Number of Special Characters I](../../3001-3500/3120-count-the-number-of-special-characters-i/)
- [1955. Count Number of Special Subsequences](../../1501-2000/1955-count-number-of-special-subsequences/)
- [828. Count Unique Characters of All Substrings of a Given String](../../0501-1000/0828-count-unique-characters-of-all-substrings-of-a-given-string/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-the-number-of-special-characters-ii/)
