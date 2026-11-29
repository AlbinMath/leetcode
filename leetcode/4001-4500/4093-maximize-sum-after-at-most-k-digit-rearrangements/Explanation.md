# LeetCode 4093: Maximize Sum After At Most K Digit Rearrangements

**LeetCode Problem #4093 — Maximize Sum After At Most K Digit Rearrangements**
Solve LeetCode Maximize Sum After At Most K Digit Rearrangements using Python and Math & Logic. This solution finds the optimal result using Mathematical Simulation & Modular Arithmetic in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Maximize Sum After At Most K Digit Rearrangements |
| LeetCode | #4093 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | Mathematical Simulation & Modular Arithmetic |
| Data Structure | Primitive Types |
| Pattern | Math & Logic |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `nums` of length `n` and an integer `k`.

In one operation, you may choose any element of `nums` and **rearrange** its decimal digits in any order to form a new integer.

Return the **maximum** possible sum of the array after performing **at most** `k` operations.

## Constraints
- `1 <= n == nums.length <= 10^5`
- `1 <= nums[i] <= 10^9`
- `1 <= k <= n`

## Examples
### Example 1
- **Input:** `nums = [123,45], k = 1`
- **Output:** `366`
- **Explanation:** We choose `nums[0] = 123` and rearrange its digits to form 321. 
 The array becomes `[321, 45]`. Thus, the total sum is `321 + 45 = 366`.

### Example 2
- **Input:** `nums = [102,90,14], k = 2`
- **Output:** `341`
- **Explanation:** We choose `nums[0] = 102` and rearrange its digits to form 210. 
 We choose `nums[2] = 14` and rearrange its digits to form 41. 
 The array becomes `[210, 90, 41]`. Thus, the total sum is `210 + 90 + 41 = 341`.

## Key Insight
Leverage **Math & Logic** with **Primitive Types** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Maximize Sum After At Most K Digit Rearrangements**, we observe the problem requirements and utilize the **Math & Logic** technique. We iterate through the inputs using **Mathematical Simulation & Modular Arithmetic**, leveraging a **Primitive Types** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Primitive Types**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [123,45], k = 1`.
2. **Processing Steps:** We apply **Mathematical Simulation & Modular Arithmetic** using our **Primitive Types**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `366`.
4. **Verification:** We choose `nums[0] = 123` and rearrange its digits to form 321. 
 The array becomes `[321, 45]`. Thus, the total sum is `321 + 45 = 366`.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Primitive Types.

## Pattern
**Math & Logic**

## Topics
- Math
- Simulation

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
class Solution:
    def maximizeSum(self, nums: list[int], k: int) -> int:
        base_sum = sum(nums)
        gains = []

        for num in nums:
            best = int("".join(sorted(str(num), reverse=True)))
            if best > num:
                gains.append(best - num)

        gains.sort(reverse=True)
        return base_sum + sum(gains[:k])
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
- [3684. Maximize Sum of At Most K Distinct Elements](../../3501-4000/3684-maximize-sum-of-at-most-k-distinct-elements/)
- [3962. Maximum Subarray Sum After at Most K Swaps](../../3501-4000/3962-maximum-subarray-sum-after-at-most-k-swaps/)
- [1005. Maximize Sum Of Array After K Negations](../../1001-1500/1005-maximize-sum-of-array-after-k-negations/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/maximize-sum-after-at-most-k-digit-rearrangements/)
