# LeetCode 4120: Count Dominant Elements

**LeetCode Problem #4120 — Count Dominant Elements**
Solve LeetCode Count Dominant Elements using Python and Two Pointers. This solution finds the optimal result using Two Pointer Convergence & Scanning in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count Dominant Elements |
| LeetCode | #4120 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | Two Pointer Convergence & Scanning |
| Data Structure | Array |
| Pattern | Two Pointers |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `nums`.

An element in `nums` is called **dominant** if it is **greater than or equal to** the average of its immediate neighbors.

The immediate neighbors of `nums[i]` are `nums[i - 1]` and `nums[i + 1]`, when those indices exist.

A single element with no neighbors is considered **dominant**.

Return the number of **dominant** elements in `nums`.

## Constraints
- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## Examples
### Example 1
- **Input:** `nums = [1,10,2]`
- **Output:** `1`
- **Explanation:** For `nums[0] = 1`, its only neighbor is 10. Since `1 < 10`, it is not dominant. 
 For `nums[1] = 10`, its neighbors are 1 and 2. Their average is `(1 + 2) / 2 = 1.5`. Since `10 > 1.5`, it is dominant. 
 For `nums[2] = 2`, its only neighbor is 10. Since `2 < 10`, it is not dominant. 
 

 Therefore, the answer is 1.

### Example 2
- **Input:** `nums = [6,4,2]`
- **Output:** `2`
- **Explanation:** For `nums[0] = 6`, its only neighbor is 4. Since `6 > 4`, it is dominant. 
 For `nums[1] = 4`, its neighbors are 6 and 2. Their average is `(6 + 2) / 2 = 4`. Since `4 = 4`, it is dominant. 
 For `nums[2] = 2`, its only neighbor is 4. Since `2 < 4`, it is not dominant. 
 

 Therefore, the answer is 2.

### Example 3
- **Input:** `nums = [7]`
- **Output:** `1`
- **Explanation:** For `nums[0] = 7`, it has no neighbors, so it is dominant. 
 

 Therefore, the answer is 1.

## Key Insight
Use two pointers moving toward each other or in parallel to process elements in a single pass without quadratic nested loops.

## Approach
To solve **Count Dominant Elements**, we observe the problem requirements and utilize the **Array / General** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,10,2]`.
2. **Processing Steps:** We apply **Two Pointer Convergence & Scanning** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `1`.
4. **Verification:** For `nums[0] = 1`, its only neighbor is 10. Since `1 < 10`, it is not dominant. 
 For `nums[1] = 10`, its neighbors are 1 and 2. Their average is `(1 + 2) / 2 = 1.5`. Since `10 > 1.5`, it is dominant. 
 For `nums[2] = 2`, its only neighbor is 10. Since `2 < 10`, it is not dominant. 
 

 Therefore, the answer is 1.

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
Python

## Source Code
- [solution.py](./solution.py)


```python
class Solution:
    def countDominantElements(self, nums):
        n = len(nums)
        ans = 0
        for i in range(n):
            nb = []
            if i > 0:
                nb.append(nums[i - 1])
            if i < n - 1:
                nb.append(nums[i + 1])
            if not nb or nums[i] * len(nb) >= sum(nb):
                ans += 1
        return ans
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
- [2148. Count Elements With Strictly Smaller and Greater Elements ](../../2001-2500/2148-count-elements-with-strictly-smaller-and-greater-elements/)
- [3005. Count Elements With Maximum Frequency](../../3001-3500/3005-count-elements-with-maximum-frequency/)
- [3405. Count the Number of Arrays with K Matching Adjacent Elements](../../3001-3500/3405-count-the-number-of-arrays-with-k-matching-adjacent-elements/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-dominant-elements/)
