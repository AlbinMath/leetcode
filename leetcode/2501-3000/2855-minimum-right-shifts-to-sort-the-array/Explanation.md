# LeetCode 2855: Minimum Right Shifts to Sort the Array

**LeetCode Problem #2855 — Minimum Right Shifts to Sort the Array**
Solve LeetCode Minimum Right Shifts to Sort the Array using JavaScript and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Right Shifts to Sort the Array |
| LeetCode | #2855 |
| Difficulty | Easy |
| Language | JavaScript |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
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
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Minimum Right Shifts to Sort the Array**, we observe the problem requirements and utilize the **Array / General** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [3,4,5,1,2]`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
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
**Array / General**

## Topics
- Array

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
By utilizing **Array / General**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [2366. Minimum Replacements to Sort the Array](../../2001-2500/2366-minimum-replacements-to-sort-the-array/)
- [3507. Minimum Pair Removal to Sort Array I](../../3501-4000/3507-minimum-pair-removal-to-sort-array-i/)
- [3510. Minimum Pair Removal to Sort Array II](../../3501-4000/3510-minimum-pair-removal-to-sort-array-ii/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-right-shifts-to-sort-the-array/)
