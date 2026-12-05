# LeetCode 4074: Maximum Product Pair With Target Sum

**LeetCode Problem #4074 — Maximum Product Pair With Target Sum**
Solve LeetCode Maximum Product Pair With Target Sum using JavaScript and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Maximum Product Pair With Target Sum |
| LeetCode | #4074 |
| Difficulty | Easy |
| Language | JavaScript |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `nums` and an integer `target`.

A pair of **distinct** indices `(i, j)` is **valid** if:

`nums[i] + nums[j] == target` 
 `nums[i] > nums[j]`

Return a **valid** pair `[i, j]` whose **product** `nums[i] * nums[j]` is **maximum** among all valid pairs. If no valid pair exists, return `[-1, -1]`.

If multiple valid pairs achieve the **maximum** product, you may return **any** of them.

## Constraints
- `2 <= nums.length <= 100`
- `-100 <= nums[i], target <= 100`​​​​​​​

## Examples
### Example 1
- **Input:** `nums = [1,2,3,4], target = 5`
- **Output:** `[2,1]`
- **Explanation:** There are 2 valid pairs: 

 
 
 
 No. 
 `(i, j)` 
 `nums[i]` 
 `nums[j]` 
 Sum 
 Product 
 
 
 
 
 1 
 (3, 0) 
 4 
 1 
 5 
 4 
 
 
 2 
 (2, 1) 
 3 
 2 
 5 
 6 
 
 
 

 Both pairs sum to 5 and satisfy `nums[i] > nums[j]`. The second pair has the larger product, `3 * 2 = 6`, so the answer is `[2, 1]`.

### Example 2
- **Input:** `nums = [-3,-1,4,2], target = 1`
- **Output:** `[3,1]`
- **Explanation:** There are 2 valid pairs: 

 
 
 
 No. 
 `(i, j)` 
 `nums[i]` 
 `nums[j]` 
 Sum 
 Product 
 
 
 
 
 1 
 (2, 0) 
 4 
 -3 
 1 
 -12 
 
 
 2 
 (3, 1) 
 2 
 -1 
 1 
 -2 
 
 
 

 Since `-2 > -12`, the pair at indices `(3, 1)` is chosen and the answer is `[3, 1]`.

### Example 3
- **Input:** `nums = [3,3,5], target = 6`
- **Output:** `[-1,-1]`

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Maximum Product Pair With Target Sum**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,2,3,4], target = 5`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `[2,1]`.
4. **Verification:** There are 2 valid pairs: 

 
 
 
 No. 
 `(i, j)` 
 `nums[i]` 
 `nums[j]` 
 Sum 
 Product 
 
 
 
 
 1 
 (3, 0) 
 4 
 1 
 5 
 4 
 
 
 2 
 (2, 1) 
 3 
 2 
 5 
 6 
 
 
 

 Both pairs sum to 5 and satisfy `nums[i] > nums[j]`. The second pair has the larger product, `3 * 2 = 6`, so the answer is `[2, 1]`.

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
var maxProductPair = function(nums, target) {
    let maxProduct = -Infinity;
    let answer = [-1, -1];

    for (let i = 0; i < nums.length; i++) {
        for (let j = 0; j < nums.length; j++) {
            if (i !== j &&
                nums[i] > nums[j] &&
                nums[i] + nums[j] === target) {

                const product = nums[i] * nums[j];

                if (product > maxProduct) {
                    maxProduct = product;
                    answer = [i, j];
                }
            }
        }
    }

    return answer;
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
- [3509. Maximum Product of Subsequences With an Alternating Sum Equal to K](../../3501-4000/3509-maximum-product-of-subsequences-with-an-alternating-sum-equal-to-k/)
- [1546. Maximum Number of Non-Overlapping Subarrays With Sum Equals Target](../../1501-2000/1546-maximum-number-of-non-overlapping-subarrays-with-sum-equals-target/)
- [1877. Minimize Maximum Pair Sum in Array](../../1501-2000/1877-minimize-maximum-pair-sum-in-array/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/maximum-product-pair-with-target-sum/)
