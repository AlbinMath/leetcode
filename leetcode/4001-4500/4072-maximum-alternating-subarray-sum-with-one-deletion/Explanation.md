# LeetCode 4072: Maximum Alternating Subarray Sum With One Deletion

**LeetCode Problem #4072 — Maximum Alternating Subarray Sum With One Deletion**
Solve LeetCode Maximum Alternating Subarray Sum With One Deletion using JavaScript and Math & Logic. This solution finds the optimal result using Mathematical Simulation & Modular Arithmetic in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Maximum Alternating Subarray Sum With One Deletion |
| LeetCode | #4072 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | Mathematical Simulation & Modular Arithmetic |
| Data Structure | Primitive Types |
| Pattern | Math & Logic |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `nums`.

You may delete **at most one** element from `nums`, then choose a ** subarray ** of the resulting array.

Return the **maximum** possible **alternating sum** of the chosen subarray.

The **alternating sum** of an array is the sum of its elements at even indices minus the sum of its elements at odd indices. The chosen subarray is **reindexed starting from 0** before calculating its alternating sum.

## Constraints
- `1 <= nums.length <= 10^5`
- `-10^5 <= nums[i] <= 10^5`

## Examples
### Example 1
- **Input:** `nums = [5,-5,1]`
- **Output:** `11`
- **Explanation:** Choose not to delete an element and select the entire array. Its alternating sum is `5 - (-5) + 1 = 11`, which is the maximum possible.

### Example 2
- **Input:** `nums = [10,-5,-100]`
- **Output:** `110`
- **Explanation:** Delete `nums[1] = -5` to obtain `[10,-100]`, then select the entire resulting array. Its alternating sum is `10 - (-100) = 110`, which is the maximum possible.

### Example 3
- **Input:** `nums = [4,7]`
- **Output:** `7`
- **Explanation:** Choose not to delete an element and select the subarray `[7]`. Its alternating sum is 7, which is the maximum possible.

## Key Insight
Leverage **Math & Logic** with **Primitive Types** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Maximum Alternating Subarray Sum With One Deletion**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [5,-5,1]`.
2. **Processing Steps:** We apply **Mathematical Simulation & Modular Arithmetic** using our **Primitive Types**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `11`.
4. **Verification:** Choose not to delete an element and select the entire array. Its alternating sum is `5 - (-5) + 1 = 11`, which is the maximum possible.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Primitive Types.

## Pattern
**Math & Logic**

## Topics
- Math
- Simulation

## Language
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var maxAlternatingSum = function(nums) {
    const NEG = -Infinity;

    let noEven = NEG;
    let noOdd = NEG;
    let delEven = NEG;
    let delOdd = NEG;

    let answer = NEG;

    for (const x of nums) {
        const oldNoEven = noEven;
        const oldNoOdd = noOdd;
        const oldDelEven = delEven;
        const oldDelOdd = delOdd;

        noOdd = Math.max(x, oldNoEven + x);
        noEven = oldNoOdd - x;

        delEven = Math.max(
            oldNoEven,
            oldDelOdd - x
        );

        delOdd = Math.max(
            oldNoOdd,
            oldDelEven + x
        );

        answer = Math.max(
            answer,
            noEven,
            noOdd,
            delEven,
            delOdd
        );
    }

    return answer;
};
```

## Why This Works
By utilizing **Math & Logic**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [1186. Maximum Subarray Sum with One Deletion](../../1001-1500/1186-maximum-subarray-sum-with-one-deletion/)
- [3487. Maximum Unique Subarray Sum After Deletion](../../3001-3500/3487-maximum-unique-subarray-sum-after-deletion/)
- [3410. Maximize Subarray Sum After Removing All Occurrences of One Element](../../3001-3500/3410-maximize-subarray-sum-after-removing-all-occurrences-of-one-element/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/maximum-alternating-subarray-sum-with-one-deletion/)
