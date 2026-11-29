# LeetCode 2855: Minimum Right Shifts to Sort the Array

**LeetCode Problem #2855 — Minimum Right Shifts to Sort the Array**
Solve LeetCode Minimum Right Shifts to Sort the Array using JavaScript and Two Pointers. This solution finds the optimal result using Two Pointer Convergence & Scanning in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Right Shifts to Sort the Array |
| LeetCode | #2855 |
| Difficulty | Easy |
| Language | JavaScript |
| Algorithm | Two Pointer Convergence & Scanning |
| Data Structure | Array |
| Pattern | Two Pointers |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a **0-indexed** array `nums` of length `n` containing **distinct** positive integers. Return *the **minimum** number of **right shifts** required to sort *`nums`* and *`-1`* if this is not possible.*

A **right shift** is defined as shifting the element at index `i` to index `(i + 1) % n`, for all indices.

## Constraints
- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`
- `nums` contains distinct integers.

## Examples
### Example 1
- **Input:** `nums = [3,4,5,1,2]`
- **Output:** `2`
- **Explanation:** After the first right shift, nums = [2,3,4,5,1].
After the second right shift, nums = [1,2,3,4,5].
Now nums is sorted; therefore the answer is 2.

### Example 2
- **Input:** `nums = [1,3,5]`
- **Output:** `0`
- **Explanation:** nums is already sorted therefore, the answer is 0.

### Example 3
- **Input:** `nums = [2,1,4]`
- **Output:** `-1`
- **Explanation:** It's impossible to sort the array using right shifts.

## Key Insight
Use two pointers moving toward each other or in parallel to process elements in a single pass without quadratic nested loops.

## Approach
To solve **Minimum Right Shifts to Sort the Array**, we observe the problem requirements and utilize the **Array / General** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [3,4,5,1,2]`.
2. **Processing Steps:** We apply **Two Pointer Convergence & Scanning** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `2`.
4. **Verification:** After the first right shift, nums = [2,3,4,5,1].
After the second right shift, nums = [1,2,3,4,5].
Now nums is sorted; therefore the answer is 2.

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
var minimumRightShifts = function(nums) {
    let n = nums.length;
    let breakPoint = -1;
    for (let i = 0; i < n; i++) {
        let next = (i + 1) % n;

        if (nums[i] > nums[next]) {
            if (breakPoint !== -1) {
                return -1;
            }

            breakPoint = i;
        }
    }

    if (breakPoint === -1) {
        return 0;
    }

    return n - breakPoint - 1;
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
- [2366. Minimum Replacements to Sort the Array](../../2001-2500/2366-minimum-replacements-to-sort-the-array/)
- [3507. Minimum Pair Removal to Sort Array I](../../3501-4000/3507-minimum-pair-removal-to-sort-array-i/)
- [3510. Minimum Pair Removal to Sort Array II](../../3501-4000/3510-minimum-pair-removal-to-sort-array-ii/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-right-shifts-to-sort-the-array/)
