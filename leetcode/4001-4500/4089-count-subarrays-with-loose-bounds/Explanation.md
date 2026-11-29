# LeetCode 4089: Count Subarrays With Loose Bounds

**LeetCode Problem #4089 — Count Subarrays With Loose Bounds**
Solve LeetCode Count Subarrays With Loose Bounds using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count Subarrays With Loose Bounds |
| LeetCode | #4089 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `nums` and two integers `minK` and `maxK`.

A **loose-bound subarray ** is a **subarray** in which every element is **greater than or equal to** `minK` and **less than or equal to** `maxK`.

Return the **number** of loose-bound subarrays in `nums`.

## Constraints
- `2 <= nums.length <= 10^5`
- `1 <= nums[i], minK, maxK <= 10^6`

## Examples
### Example 1
- **Input:** `nums = [1,4,7,3], minK = 1, maxK = 5`
- **Output:** `4`
- **Explanation:** The loose-bound subarrays are `[1]`, `[4]`, `[3]`, and `[1, 4]`. The minimum value in these subarrays is at least `minK = 1` and the maximum value is at most `maxK = 5`.

### Example 2
- **Input:** `nums = [1,1], minK = 1, maxK = 1`
- **Output:** `3`
- **Explanation:** The loose-bound subarrays are `[1]`, `[1]`, and `[1, 1]`. The minimum value in these subarrays is at least `minK = 1` and the maximum value is at most `maxK = 1`.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Count Subarrays With Loose Bounds**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,4,7,3], minK = 1, maxK = 5`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `4`.
4. **Verification:** The loose-bound subarrays are `[1]`, `[4]`, `[3]`, and `[1, 4]`. The minimum value in these subarrays is at least `minK = 1` and the maximum value is at most `maxK = 5`.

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
    def countSubarrays(self, nums: list[int], minK: int, maxK: int) -> int:
        ans = 0
        streak = 0
        for num in nums:
            if minK <= num <= maxK:
                streak += 1
                ans += streak
            else:
                streak = 0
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
- [2444. Count Subarrays With Fixed Bounds](../../2001-2500/2444-count-subarrays-with-fixed-bounds/)
- [1248. Count Number of Nice Subarrays](../../1001-1500/1248-count-number-of-nice-subarrays/)
- [2302. Count Subarrays With Score Less Than K](../../2001-2500/2302-count-subarrays-with-score-less-than-k/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-subarrays-with-loose-bounds/)
