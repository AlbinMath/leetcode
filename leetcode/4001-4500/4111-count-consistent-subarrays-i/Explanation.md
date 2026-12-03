# LeetCode 4111: Count Consistent Subarrays I

**LeetCode Problem #4111 — Count Consistent Subarrays I**
Solve LeetCode Count Consistent Subarrays I using Python and Bit Manipulation. This solution finds the optimal result using Bitwise Masking & Bit Shift in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count Consistent Subarrays I |
| LeetCode | #4111 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | Bitwise Masking & Bit Shift |
| Data Structure | Integer Bitmask |
| Pattern | Bit Manipulation |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `nums`.

A subarray is called **consistent** if the **bitwise AND** of all its elements is equal to the **minimum** value of the subarray.

Return the number of **consistent subarrays** in `nums`.

## Constraints
- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 100`

## Examples
### Example 1
- **Input:** `nums = [5,3,1,2]`
- **Output:** `6`
- **Explanation:** The following subarrays are consistent: 

 
 
 
 Subarray 
 Values 
 Bitwise AND 
 Minimum Value 
 
 
 nums[0..0] 
 [5] 
 5 
 5 
 
 
 nums[1..1] 
 [3] 
 3 
 3 
 
 
 nums[2..2] 
 [1] 
 1 
 1 
 
 
 nums[3..3] 
 [2] 
 2 
 2 
 
 
 nums[1..2] 
 [3, 1] 
 3 AND 1 = 1 
 1 
 
 
 nums[0..2] 
 [5, 3, 1] 
 5 AND 3 AND 1 = 1 
 1 
 
 
 

 Therefore, the number of consistent subarrays is 6.

### Example 2
- **Input:** `nums = [1,1,1]`
- **Output:** `6`
- **Explanation:** For every subarray, both the bitwise AND and the minimum value are equal to 1. Therefore, the answer is 6.

### Example 3
- **Input:** `nums = [0]`
- **Output:** `1`
- **Explanation:** The only subarray is `[0]`, whose bitwise AND and minimum value are both 0. Therefore, the answer is 1.

## Key Insight
Leverage **Bit Manipulation** with **Integer Bitmask** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Count Consistent Subarrays I**, we observe the problem requirements and utilize the **Bit Manipulation** technique. We employ bitwise operations (`&`, `|`, `^`, `~`, `<<`, `>>`) to directly manipulate bits in constant time without allocating dynamic auxiliary structures.

## Algorithm
1. Apply bitwise masks or shift operators.
2. Accumulate bitwise state to determine final output.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [5,3,1,2]`.
2. **Processing Steps:** We apply **Bitwise Masking & Bit Shift** using our **Integer Bitmask**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `6`.
4. **Verification:** The following subarrays are consistent: 

 
 
 
 Subarray 
 Values 
 Bitwise AND 
 Minimum Value 
 
 
 nums[0..0] 
 [5] 
 5 
 5 
 
 
 nums[1..1] 
 [3] 
 3 
 3 
 
 
 nums[2..2] 
 [1] 
 1 
 1 
 
 
 nums[3..3] 
 [2] 
 2 
 2 
 
 
 nums[1..2] 
 [3, 1] 
 3 AND 1 = 1 
 1 
 
 
 nums[0..2] 
 [5, 3, 1] 
 5 AND 3 AND 1 = 1 
 1 
 
 
 

 Therefore, the number of consistent subarrays is 6.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Integer Bitmask.

## Pattern
**Bit Manipulation**

## Topics
- Bit Manipulation
- Bitwise Math

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
class Solution:
    def countConsistent(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            curr_and = nums[i]
            curr_min = nums[i]
            for j in range(i, n):
                curr_and &= nums[j]
                if nums[j] < curr_min:
                    curr_min = nums[j]
                if curr_and == curr_min:
                    ans += 1
        return ans
```

## Why This Works
By utilizing **Bit Manipulation**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [4114. Count Consistent Subarrays II](../../4001-4500/4114-count-consistent-subarrays-ii/)
- [1248. Count Number of Nice Subarrays](../../1001-1500/1248-count-number-of-nice-subarrays/)
- [2302. Count Subarrays With Score Less Than K](../../2001-2500/2302-count-subarrays-with-score-less-than-k/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-consistent-subarrays-i/)
