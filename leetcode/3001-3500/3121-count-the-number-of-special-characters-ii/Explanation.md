# LeetCode 3121: Count the Number of Special Characters II

**LeetCode Problem #3121 — Count the Number of Special Characters II**
Solve LeetCode Count the Number of Special Characters II using JavaScript and Two Pointers. This solution finds the optimal result using Two Pointer Convergence & Scanning in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count the Number of Special Characters II |
| LeetCode | #3121 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | Two Pointer Convergence & Scanning |
| Data Structure | Array |
| Pattern | Two Pointers |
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
Use two pointers moving toward each other or in parallel to process elements in a single pass without quadratic nested loops.

## Approach
To solve **Count the Number of Special Characters II**, we observe the problem requirements and utilize the **Array / General** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `word = "aaAbcBC"`.
2. **Processing Steps:** We apply **Two Pointer Convergence & Scanning** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `3`.
4. **Verification:** The special characters are `'a'`, `'b'`, and `'c'`.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Array.

## Pattern
**Two Pointers**

## Topics
- Two Pointers
- Array
- Sorting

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
By utilizing **Two Pointers**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Failing to sort the array when ordering is required.
2. Not skipping duplicate elements leading to non-unique pairs.
3. Pointer out-of-bounds errors on edge inputs.

## Interview Notes
- **Tests:** In-place array traversal, duplicate elimination, and pointer convergence.
- **Follow-up:** Can this approach be extended to 3Sum or 4Sum variants?

## Related Problems
- [3120. Count the Number of Special Characters I](../../3001-3500/3120-count-the-number-of-special-characters-i/)
- [1955. Count Number of Special Subsequences](../../1501-2000/1955-count-number-of-special-subsequences/)
- [828. Count Unique Characters of All Substrings of a Given String](../../0501-1000/0828-count-unique-characters-of-all-substrings-of-a-given-string/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-the-number-of-special-characters-ii/)
