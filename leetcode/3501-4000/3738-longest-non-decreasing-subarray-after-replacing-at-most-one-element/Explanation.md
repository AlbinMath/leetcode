# LeetCode 3738: Longest Non-Decreasing Subarray After Replacing at Most One Element

**LeetCode Problem #3738 — Longest Non-Decreasing Subarray After Replacing at Most One Element**
Solve LeetCode Longest Non-Decreasing Subarray After Replacing at Most One Element using Python and Two Pointers. This solution finds the optimal result using Two Pointer Convergence & Scanning in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Longest Non-Decreasing Subarray After Replacing at Most One Element |
| LeetCode | #3738 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | Two Pointer Convergence & Scanning |
| Data Structure | Array |
| Pattern | Two Pointers |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `nums`.

You are allowed to replace **at most** one element in the array with any other integer value of your choice.

Return the length of the **longest non-decreasing subarray ** that can be obtained after performing at most one replacement.

An array is said to be **non-decreasing** if each element is greater than or equal to its previous one (if it exists).

## Constraints
- `1 <= nums.length <= 10^5`
- `-10^9 <= nums[i] <= 10^9`​​​​​​​

## Examples
### Example 1
- **Input:** `nums = [1,2,3,1,2]`
- **Output:** `4`
- **Explanation:** Replacing `nums[3] = 1` with 3 gives the array [1, 2, 3, 3, 2]. 

 The longest non-decreasing subarray is [1, 2, 3, 3], which has a length of 4.

### Example 2
- **Input:** `nums = [2,2,2,2,2]`
- **Output:** `5`
- **Explanation:** All elements in `nums` are equal, so it is already non-decreasing and the entire `nums` forms a subarray of length 5.

## Key Insight
Use two pointers moving toward each other or in parallel to process elements in a single pass without quadratic nested loops.

## Approach
To solve **Longest Non-Decreasing Subarray After Replacing at Most One Element**, we observe the problem requirements and utilize the **Array / General** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,2,3,1,2]`.
2. **Processing Steps:** We apply **Two Pointer Convergence & Scanning** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `4`.
4. **Verification:** Replacing `nums[3] = 1` with 3 gives the array [1, 2, 3, 3, 2]. 

 The longest non-decreasing subarray is [1, 2, 3, 3], which has a length of 4.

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
    def longestSubarray(self, nums):
        n = len(nums)
        if n <= 2:
            return n
        left = [1] * n
        right = [1] * n
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                left[i] = left[i - 1] + 1
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left)
        for i in range(n):
            if i == 0:
                ans = max(ans, 1 + right[1])
            elif i == n - 1:
                ans = max(ans, left[n - 2] + 1)
            else:
                ans = max(ans, left[i - 1] + 1, right[i + 1] + 1)
                if nums[i - 1] <= nums[i + 1]:
                    ans = max(ans, left[i - 1] + 1 + right[i + 1])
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
- [3830. Longest Alternating Subarray After Removing At Most One Element](../../3501-4000/3830-longest-alternating-subarray-after-removing-at-most-one-element/)
- [3872. Longest Arithmetic Sequence After Changing At Most One Element](../../3501-4000/3872-longest-arithmetic-sequence-after-changing-at-most-one-element/)
- [1493. Longest Subarray of 1's After Deleting One Element](../../1001-1500/1493-longest-subarray-of-1s-after-deleting-one-element/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/)
