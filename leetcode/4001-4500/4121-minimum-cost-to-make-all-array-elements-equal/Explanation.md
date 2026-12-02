# LeetCode 4121: Minimum Cost to Make All Array Elements Equal

**LeetCode Problem #4121 — Minimum Cost to Make All Array Elements Equal**
Solve LeetCode Minimum Cost to Make All Array Elements Equal using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Cost to Make All Array Elements Equal |
| LeetCode | #4121 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `nums` of length `n`.

You may perform **any** of the following operations **any** number of times, in **any** order.

** Prefix operation**: Choose an index `i` such that `0 < i < n - 1`, and set **all** elements from index 0 to `i - 1` to `nums[i]`. The cost of this operation is `i * nums[i]`. 
 **Suffix operation**: Choose an index `i` such that `0 < i < n - 1`, and set **all** elements from index `i + 1` to `n - 1` to `nums[i]`. The cost of this operation is `(n - i - 1) * nums[i]`.

The cost is based on the **current** value of `nums[i]` and includes every element in the chosen prefix or suffix, even if it already equals `nums[i]`.

Return the **minimum total cost** required to make **all** elements of `nums` equal.

## Constraints
- `3 <= n == nums.length <= 10^5`
- `1 <= nums[i] <= 10^9`

## Examples
### Example 1
- **Input:** `nums = [1,2,3]`
- **Output:** `4`
- **Explanation:** One sequence of operations that achieves the minimum cost is as follows: 

 
 
 
 nums 
 Operation 
 i 
 Modified nums 
 Cost 
 
 
 
 
 [1, 2, 3] 
 Suffix 
 1 
 [1, 2, 2] 
 (3 - 1 - 1) * 2 = 2 
 
 
 [1, 2, 2] 
 Prefix 
 1 
 [2, 2, 2] 
 1 * 2 = 2 
 
 
 

 Hence, the total cost is `2 + 2 = 4`.

### Example 2
- **Input:** `nums = [3,3,3,6,3,3]`
- **Output:** `9`
- **Explanation:** One sequence of operations that achieves the minimum cost is as follows: 

 
 
 
 nums 
 Operation 
 i 
 Modified nums 
 Cost 
 
 
 
 
 [3, 3, 3, 6, 3, 3] 
 Suffix 
 2 
 [3, 3, 3, 3, 3, 3] 
 (6 - 2 - 1) * 3 = 9 
 
 
 

 Hence, the total cost is 9.

### Example 3
- **Input:** `nums = [3,4,4,5,4,4,3]`
- **Output:** `20`
- **Explanation:** One sequence of operations that achieves the minimum cost is as follows: 

 
 
 
 nums 
 Operation 
 i 
 Modified nums 
 Cost 
 
 
 
 
 [3, 4, 4, 5, 4, 4, 3] 
 Prefix 
 4 
 [4, 4, 4, 4, 4, 4, 3] 
 4 * 4 = 16 
 
 
 [4, 4, 4, 4, 4, 4, 3] 
 Suffix 
 5 
 [4, 4, 4, 4, 4, 4, 4] 
 (7 - 5 - 1) * 4 = 4 
 
 
 

 Hence, the total cost is `16 + 4 = 20`.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Minimum Cost to Make All Array Elements Equal**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,2,3]`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `4`.
4. **Verification:** One sequence of operations that achieves the minimum cost is as follows: 

 
 
 
 nums 
 Operation 
 i 
 Modified nums 
 Cost 
 
 
 
 
 [1, 2, 3] 
 Suffix 
 1 
 [1, 2, 2] 
 (3 - 1 - 1) * 2 = 2 
 
 
 [1, 2, 2] 
 Prefix 
 1 
 [2, 2, 2] 
 1 * 2 = 2 
 
 
 

 Hence, the total cost is `2 + 2 = 4`.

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
    def minCost(self, nums):
        n = len(nums)
        ans = float('inf')
        i = 0
        while i < n:
            j = i
            while j + 1 < n and nums[j + 1] == nums[i]:
                j += 1
            if j >= 1 and i <= n - 2:
                ans = min(ans, nums[i] * (i + (n - 1 - j)))
            i = j + 1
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
- [2602. Minimum Operations to Make All Array Elements Equal](../../2501-3000/2602-minimum-operations-to-make-all-array-elements-equal/)
- [2654. Minimum Number of Operations to Make All Array Elements Equal to 1](../../2501-3000/2654-minimum-number-of-operations-to-make-all-array-elements-equal-to-1/)
- [2772. Apply Operations to Make All Array Elements Equal to Zero](../../2501-3000/2772-apply-operations-to-make-all-array-elements-equal-to-zero/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-cost-to-make-all-array-elements-equal/)
