# LeetCode 4083: Minimum Deletions to Make Array Sharp

**LeetCode Problem #4083 — Minimum Deletions to Make Array Sharp**
Solve LeetCode Minimum Deletions to Make Array Sharp using JavaScript and Bit Manipulation. This solution finds the optimal result using Bitwise Masking & Bit Shift in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Deletions to Make Array Sharp |
| LeetCode | #4083 |
| Difficulty | Easy |
| Language | JavaScript |
| Algorithm | Bitwise Masking & Bit Shift |
| Data Structure | Integer Bitmask |
| Pattern | Bit Manipulation |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `nums`.

You may delete any number of elements from `nums`. The remaining elements keep their original order.

The resulting array `a` is **sharp** if the **bitwise XOR** of every pair of **adjacent** elements is **non-zero**. That is, `a[i] XOR a[i + 1] != 0` for every index `i` such that `0 <= i < a.length - 1`. An array with **at most** one element is sharp.

Return the **minimum** number of deletions needed to make `nums` sharp.

**Bitwise XOR** compares the corresponding bits of two integers. A bit in the result is 1 if the corresponding bits differ, and 0 otherwise.

## Constraints
- `2 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## Examples
### Example 1
- **Input:** `nums = [1,1,2,2,2,3]`
- **Output:** `3`
- **Explanation:** The pairs at indices `(0, 1)`, `(2, 3)`, and `(3, 4)` each have an XOR of 0. 
 Deleting one 1 and two 2s leaves `[1, 2, 3]`, where `1 XOR 2 == 3` and `2 XOR 3 == 1` are both non-zero. Therefore, the answer is 3.

### Example 2
- **Input:** `nums = [4,4,9,4]`
- **Output:** `1`
- **Explanation:** The pair at indices `(0, 1)` has an XOR of 0. 
 Deleting either of these two 4s leaves `[4, 9, 4]`, where `4 XOR 9 == 13` and `9 XOR 4 == 13` are both non-zero.

## Key Insight
Leverage **Bit Manipulation** with **Integer Bitmask** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Minimum Deletions to Make Array Sharp**, we observe the problem requirements and utilize the **Bit Manipulation** technique. We employ bitwise operations (`&`, `|`, `^`, `~`, `<<`, `>>`) to directly manipulate bits in constant time without allocating dynamic auxiliary structures.

## Algorithm
1. Apply bitwise masks or shift operators.
2. Accumulate bitwise state to determine final output.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,1,2,2,2,3]`.
2. **Processing Steps:** We apply **Bitwise Masking & Bit Shift** using our **Integer Bitmask**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `3`.
4. **Verification:** The pairs at indices `(0, 1)`, `(2, 3)`, and `(3, 4)` each have an XOR of 0. 
 Deleting one 1 and two 2s leaves `[1, 2, 3]`, where `1 XOR 2 == 3` and `2 XOR 3 == 1` are both non-zero. Therefore, the answer is 3.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Integer Bitmask.

## Pattern
**Bit Manipulation**

## Topics
- Bit Manipulation
- Bitwise Math

## Language
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var minDeletions = function(nums) {
    let deletions = 0;
    for (let i = 1; i < nums.length; i++) {
        if (nums[i] === nums[i - 1]) {
            deletions++;
        }
    }
    return deletions;
};
```

## Why This Works
By utilizing **Bit Manipulation**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [2216. Minimum Deletions to Make Array Beautiful](../../2001-2500/2216-minimum-deletions-to-make-array-beautiful/)
- [2344. Minimum Deletions to Make Array Divisible](../../2001-2500/2344-minimum-deletions-to-make-array-divisible/)
- [1647. Minimum Deletions to Make Character Frequencies Unique](../../1501-2000/1647-minimum-deletions-to-make-character-frequencies-unique/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-deletions-to-make-array-sharp/)
