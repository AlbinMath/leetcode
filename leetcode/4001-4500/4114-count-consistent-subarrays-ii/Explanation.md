# LeetCode 4114: Count Consistent Subarrays II

**LeetCode Problem #4114 — Count Consistent Subarrays II**
Solve LeetCode Count Consistent Subarrays II using Python and Two Pointers. This solution finds the optimal result using Two Pointer Convergence & Scanning in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count Consistent Subarrays II |
| LeetCode | #4114 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | Two Pointer Convergence & Scanning |
| Data Structure | Array |
| Pattern | Two Pointers |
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
Use two pointers moving toward each other or in parallel to process elements in a single pass without quadratic nested loops.

## Approach
To solve **Count Consistent Subarrays II**, we observe the problem requirements and utilize the **Bit Manipulation** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [5,3,1,2]`.
2. **Processing Steps:** We apply **Two Pointer Convergence & Scanning** using our **Array**:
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
By utilizing **Two Pointers**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Failing to sort the array when ordering is required.
2. Not skipping duplicate elements leading to non-unique pairs.
3. Pointer out-of-bounds errors on edge inputs.

## Interview Notes
- **Tests:** In-place array traversal, duplicate elimination, and pointer convergence.
- **Follow-up:** Can this approach be extended to 3Sum or 4Sum variants?

## Related Problems
- [4111. Count Consistent Subarrays I](../../4001-4500/4111-count-consistent-subarrays-i/)
- [1248. Count Number of Nice Subarrays](../../1001-1500/1248-count-number-of-nice-subarrays/)
- [1684. Count the Number of Consistent Strings](../../1501-2000/1684-count-the-number-of-consistent-strings/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-consistent-subarrays-ii/)
