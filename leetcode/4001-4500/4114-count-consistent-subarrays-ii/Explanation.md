# LeetCode 4114: Count Consistent Subarrays II

**LeetCode Problem #4114 — Count Consistent Subarrays II**
Solve LeetCode Count Consistent Subarrays II using Python and Bit Manipulation. This solution finds the optimal result using Bitwise Masking & Bit Shift in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count Consistent Subarrays II |
| LeetCode | #4114 |
| Difficulty | Hard |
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
- `1 <= nums.length <= 2 * 10^​​​​​​​5`
- `0 <= nums[i] <= 10^6`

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
To solve **Count Consistent Subarrays II**, we observe the problem requirements and utilize the **Bit Manipulation** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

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
        max_val = max(nums)
        last_pos = [-1] * (max_val + 1)
        
        ans = 0
        suffix_ands = []
        
        for r, x in enumerate(nums):
            last_pos[x] = r
            
            new_ands = []
            for val, start_idx in suffix_ands:
                nxt_val = val & x
                if new_ands and new_ands[-1][0] == nxt_val:
                    continue
                new_ands.append([nxt_val, start_idx])
                
            if not new_ands or new_ands[-1][0] != x:
                new_ands.append([x, r])
                
            suffix_ands = new_ands
            
            m_len = len(suffix_ands)
            for idx in range(m_len):
                val, l_start = suffix_ands[idx]
                l_end = suffix_ands[idx + 1][1] - 1 if idx + 1 < m_len else r
                
                lp = last_pos[val]
                if lp >= l_start:
                    valid_end = lp if lp < l_end else l_end
                    ans += valid_end - l_start + 1
                    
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
- [4111. Count Consistent Subarrays I](../../4001-4500/4111-count-consistent-subarrays-i/)
- [1248. Count Number of Nice Subarrays](../../1001-1500/1248-count-number-of-nice-subarrays/)
- [2302. Count Subarrays With Score Less Than K](../../2001-2500/2302-count-subarrays-with-score-less-than-k/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-consistent-subarrays-ii/)
