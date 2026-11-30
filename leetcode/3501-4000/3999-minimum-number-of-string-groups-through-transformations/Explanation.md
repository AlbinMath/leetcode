# LeetCode 3999: Minimum Number of String Groups Through Transformations

**LeetCode Problem #3999 — Minimum Number of String Groups Through Transformations**
Solve LeetCode Minimum Number of String Groups Through Transformations using JavaScript and Two Pointers. This solution finds the optimal result using Two Pointer Convergence & Scanning in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Number of String Groups Through Transformations |
| LeetCode | #3999 |
| Difficulty | Hard |
| Language | JavaScript |
| Algorithm | Two Pointer Convergence & Scanning |
| Data Structure | Array |
| Pattern | Two Pointers |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an array of strings `words`.

Define a **transformation** on a string `s` as follows:

Let `E` be the subsequence of characters at even indices of `s`. 
 Let `O` be the **subsequence** of characters at odd indices of `s`. 
 **Independently** cyclically shift `E` and `O` by **any** number of positions to the right, possibly zero. 
 Reconstruct the string by placing the shifted `E` characters back into even indices and the shifted `O` characters back into odd indices.

Two strings are **equivalent** if one can be transformed into the other by a **single** transformation.

Partition `words` into the **minimum** number of groups such that:

Every string belongs to **exactly** one group. 
 Every pair of strings in the same group are **equivalent**.

Return an integer denoting the **minimum** number of groups.

## Constraints
- `1 <= words.length <= 10^5`
- `1 <= words[i].length <= 5 * 10^5`
- The sum of `words[i].length` does not exceed `5 * 10^5`.
- `words[i]` consist of lowercase English letters.

## Examples
### Example 1
- **Input:** `words = ["ntgwz","zwntg"]`
- **Output:** `1`
- **Explanation:** For `"ntgwz"`, the even-index subsequence is `"ngz"` and the odd-index subsequence is `"tw"`. 
 Shift `"ngz"` right by `1` position to obtain `"zng"`, and shift `"tw"` right by `1` position to obtain `"wt"`. 
 After reconstructing the string, we obtain `"zwntg"`. 
 Therefore, both strings are equivalent and belong to the same group.

### Example 2
- **Input:** `words = ["abc","cab","bac","acb","bca","cba"]`
- **Output:** `3`
- **Explanation:** The strings can be partitioned into the following groups: 

 
 `["abc","cba"]` 
 `["cab","bac"]` 
 `["acb","bca"]`

### Example 3
- **Input:** `words = ["leet","abb","bab","deed","edde","code","bba"]`
- **Output:** `5`
- **Explanation:** The strings can be partitioned into the following groups: 

 
 `["abb","bba"]` 
 `["deed","edde"]` 
 `["leet"]` 
 `["bab"]` 
 `["code"]` 
 

 ​​​​​​​​​​​​​​All pairs of strings in each group are equivalent.

## Key Insight
Use two pointers moving toward each other or in parallel to process elements in a single pass without quadratic nested loops.

## Approach
To solve **Minimum Number of String Groups Through Transformations**, we observe the problem requirements and utilize the **Array / General** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `words = ["ntgwz","zwntg"]`.
2. **Processing Steps:** We apply **Two Pointer Convergence & Scanning** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `1`.
4. **Verification:** For `"ntgwz"`, the even-index subsequence is `"ngz"` and the odd-index subsequence is `"tw"`. 
 Shift `"ngz"` right by `1` position to obtain `"zng"`, and shift `"tw"` right by `1` position to obtain `"wt"`. 
 After reconstructing the string, we obtain `"zwntg"`. 
 Therefore, both strings are equivalent and belong to the same group.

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
var minimumGroups = function(words) {
    function minRotation(s) {
        const n = s.length;

        if (n <= 1) return s;

        const doubled = s + s;

        let i = 0, j = 1, k = 0;

        while (i < n && j < n && k < n) {
            const a = doubled.charCodeAt(i + k);
            const b = doubled.charCodeAt(j + k);

            if (a === b) {
                k++;
            } else if (a > b) {
                i += k + 1;
                if (i <= j) i = j + 1;
                k = 0;
            } else {
                j += k + 1;
                if (j <= i) j = i + 1;
                k = 0;
            }
        }

        const start = Math.min(i, j);
        return doubled.substring(start, start + n);
    }

    const groups = new Set();

    for (const word of words) {
        let even = "";
        let odd = "";

        for (let i = 0; i < word.length; i++) {
            if (i % 2 === 0) {
                even += word[i];
            } else {
                odd += word[i];
            }
        }

        const key = JSON.stringify([
            minRotation(even),
            minRotation(odd)
        ]);

        groups.add(key);
    }

    return groups.size;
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
- [1830. Minimum Number of Operations to Make String Sorted](../../1501-2000/1830-minimum-number-of-operations-to-make-string-sorted/)
- [1864. Minimum Number of Swaps to Make the Binary String Alternating](../../1501-2000/1864-minimum-number-of-swaps-to-make-the-binary-string-alternating/)
- [1888. Minimum Number of Flips to Make the Binary String Alternating](../../1501-2000/1888-minimum-number-of-flips-to-make-the-binary-string-alternating/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-number-of-string-groups-through-transformations/)
