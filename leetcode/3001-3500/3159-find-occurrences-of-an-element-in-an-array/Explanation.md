# LeetCode 3159: Find Occurrences of an Element in an Array

**LeetCode Problem #3159 — Find Occurrences of an Element in an Array**
Solve LeetCode Find Occurrences of an Element in an Array using JavaScript and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Find Occurrences of an Element in an Array |
| LeetCode | #3159 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `nums`, an integer array `queries`, and an integer `x`.

For each `queries[i]`, you need to find the index of the `queries[i]^th` occurrence of `x` in the `nums` array. If there are fewer than `queries[i]` occurrences of `x`, the answer should be -1 for that query.

Return an integer array `answer` containing the answers to all queries.

## Constraints
- `1 <= nums.length, queries.length <= 10^5`
- `1 <= queries[i] <= 10^5`
- `1 <= nums[i], x <= 10^4`

## Examples
### Example 1
- **Input:** `nums = [1,3,1,7], queries = [1,3,2,4], x = 1`
- **Output:** `[0,-1,2,-1]`
- **Explanation:** For the 1^st query, the first occurrence of 1 is at index 0. 
 For the 2^nd query, there are only two occurrences of 1 in `nums`, so the answer is -1. 
 For the 3^rd query, the second occurrence of 1 is at index 2. 
 For the 4^th query, there are only two occurrences of 1 in `nums`, so the answer is -1.

### Example 2
- **Input:** `nums = [1,2,3], queries = [10], x = 5`
- **Output:** `[-1]`
- **Explanation:** For the 1^st query, 5 doesn't exist in `nums`, so the answer is -1.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Find Occurrences of an Element in an Array**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,3,1,7], queries = [1,3,2,4], x = 1`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `[0,-1,2,-1]`.
4. **Verification:** For the 1^st query, the first occurrence of 1 is at index 0. 
 For the 2^nd query, there are only two occurrences of 1 in `nums`, so the answer is -1. 
 For the 3^rd query, the second occurrence of 1 is at index 2. 
 For the 4^th query, there are only two occurrences of 1 in `nums`, so the answer is -1.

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
var occurrencesOfElement = function(nums, queries, x) {
    const positions = [];

    for (let i = 0; i < nums.length; i++) {
        if (nums[i] === x) {
            positions.push(i);
        }
    }

    const answer = [];

    for (const q of queries) {
        const index = q - 1;

        if (index < positions.length) {
            answer.push(positions[index]);
        } else {
            answer.push(-1);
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
- [34. Find First and Last Position of Element in Sorted Array](../../0001-0500/0034-find-first-and-last-position-of-element-in-sorted-array/)
- [3410. Maximize Subarray Sum After Removing All Occurrences of One Element](../../3001-3500/3410-maximize-subarray-sum-after-removing-all-occurrences-of-one-element/)
- [3940. Limit Occurrences in Sorted Array](../../3501-4000/3940-limit-occurrences-in-sorted-array/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/find-occurrences-of-an-element-in-an-array/)
