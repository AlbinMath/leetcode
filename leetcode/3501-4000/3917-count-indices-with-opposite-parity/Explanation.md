# LeetCode 3917: Count Indices With Opposite Parity

**LeetCode Problem #3917 — Count Indices With Opposite Parity**
Solve LeetCode Count Indices With Opposite Parity using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count Indices With Opposite Parity |
| LeetCode | #3917 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `nums` of length `n`.

The **score** of an index `i` is defined as the number of indices `j` such that:

`i < j < n`, and 
 `nums[i]` and `nums[j]` have different parity (one is even and the other is odd).

Return an integer array `answer` of length `n`, where `answer[i]` is the score of index `i`.

## Constraints
- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## Examples
### Example 1
- **Input:** `nums = [1,2,3,4]`
- **Output:** `[2,1,1,0]`
- **Explanation:** `nums[0] = 1`, which is odd. Thus, the indices `j = 1` and `j = 3` satisfy the conditions, so the score of index 0 is 2. 
 `nums[1] = 2`, which is even. Thus, the index `j = 2` satisfies the conditions, so the score of index 1 is 1. 
 `nums[2] = 3`, which is odd. Thus, the index `j = 3` satisfies the conditions, so the score of index 2 is 1. 
 `nums[3] = 4`, which is even. Thus, no index satisfies the conditions, so the score of index 3 is 0. 
 

 Thus, the `answer = [2, 1, 1, 0]`.

### Example 2
- **Input:** `nums = [1]`
- **Output:** `[0]`
- **Explanation:** There is only one element in `nums`. Thus, the score of index 0 is 0.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Count Indices With Opposite Parity**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,2,3,4]`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `[2,1,1,0]`.
4. **Verification:** `nums[0] = 1`, which is odd. Thus, the indices `j = 1` and `j = 3` satisfy the conditions, so the score of index 0 is 2. 
 `nums[1] = 2`, which is even. Thus, the index `j = 2` satisfies the conditions, so the score of index 1 is 1. 
 `nums[2] = 3`, which is odd. Thus, the index `j = 3` satisfies the conditions, so the score of index 2 is 1. 
 `nums[3] = 4`, which is even. Thus, no index satisfies the conditions, so the score of index 3 is 0. 
 

 Thus, the `answer = [2, 1, 1, 0]`.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Array.

## Pattern
**Array / General**

## Topics
- Array

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
class Solution:
    def countOppositeParity(self, nums):
        n = len(nums)
        cnt = [0, 0]  
        ans = [0] * n
        for i in range(n - 1, -1, -1):
            p = nums[i] & 1
            ans[i] = cnt[1 - p]
            cnt[p] += 1
        return ans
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
- [3833. Count Dominant Indices](../../3501-4000/3833-count-dominant-indices/)
- [2089. Find Target Indices After Sorting Array](../../2001-2500/2089-find-target-indices-after-sorting-array/)
- [2164. Sort Even and Odd Indices Independently](../../2001-2500/2164-sort-even-and-odd-indices-independently/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-indices-with-opposite-parity/)
