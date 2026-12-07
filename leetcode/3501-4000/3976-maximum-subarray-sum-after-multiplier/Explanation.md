# LeetCode 3976: Maximum Subarray Sum After Multiplier

**LeetCode Problem #3976 — Maximum Subarray Sum After Multiplier**
Solve LeetCode Maximum Subarray Sum After Multiplier using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Maximum Subarray Sum After Multiplier |
| LeetCode | #3976 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `nums` and a positive integer `k`.

You must choose **exactly** one subarray of `nums` and perform **exactly** one of the following operations:

Multiply each number in the chosen subarray by `k`. 
 Divide each number in the chosen subarray by `k`.
 
 When dividing a positive number by `k`, use the **floor** value of the division result. 
 When dividing a negative number by `k`, use the **ceiling** value of the division result.

Return the **maximum** possible sum of a **non-empty** subarray in the resulting array.

Note that the subarray chosen for the operation and the subarray chosen for the sum may be **different**.

## Constraints
- `1 <= nums.length <= 10^5`
- `-10^5 <= nums[i] <= 10^5`
- `1 <= k <= 10^5`

## Examples
### Example 1
- **Input:** `nums = [1,-2,3,4,-5], k = 2`
- **Output:** `14`
- **Explanation:** Multiply each number in the subarray `[3, 4]` by 2. 
 This results in `nums = [1, -2, 6, 8, -5]`. 
 The subarray with the largest sum is `[6, 8]`, so the output is `6 + 8 = 14`.

### Example 2
- **Input:** `nums = [-5,-4,-3], k = 2`
- **Output:** `-1`
- **Explanation:** Divide each number in the subarray `[-3]` by 2. 
 This results in `nums = [-5, -4, -1]`. 
 The subarray with the largest sum is `[-1]`, so the output is -1.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Maximum Subarray Sum After Multiplier**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,-2,3,4,-5], k = 2`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `14`.
4. **Verification:** Multiply each number in the subarray `[3, 4]` by 2. 
 This results in `nums = [1, -2, 6, 8, -5]`. 
 The subarray with the largest sum is `[6, 8]`, so the output is `6 + 8 = 14`.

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
    def maxSubarraySum(self, nums, k):
        n = len(nums)
        NEG = float('-inf')

        def kadane(a):
            best = NEG
            cur = 0
            for x in a:
                cur = max(cur, 0) + x
                best = max(best, cur)
            return best

        def run(t):
            s0 = s1 = s2 = NEG
            best = NEG
            for x, tv in zip(nums, t):
                n0 = max(s0, 0) + x
                n1 = max(s1, s0, 0) + tv
                n2 = max(s1, s2) + x
                s0, s1, s2 = n0, n1, n2
                best = max(best, s1, s2)
            return best

        mul = [x * k for x in nums]
        div = [x // k if x >= 0 else -((-x) // k) for x in nums]
        ans = max(run(mul), run(div))
        if n >= 2:
            ans = max(ans, kadane(nums[:-1]), kadane(nums[1:]))
        return int(ans)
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
- [3487. Maximum Unique Subarray Sum After Deletion](../../3001-3500/3487-maximum-unique-subarray-sum-after-deletion/)
- [3962. Maximum Subarray Sum After at Most K Swaps](../../3501-4000/3962-maximum-subarray-sum-after-at-most-k-swaps/)
- [2382. Maximum Segment Sum After Removals](../../2001-2500/2382-maximum-segment-sum-after-removals/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/maximum-subarray-sum-after-multiplier/)
