# LeetCode 3741: Minimum Distance Between Three Equal Elements II

**LeetCode Problem #3741 — Minimum Distance Between Three Equal Elements II**
Solve LeetCode Minimum Distance Between Three Equal Elements II using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Distance Between Three Equal Elements II |
| LeetCode | #3741 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `nums`.

A tuple `(i, j, k)` of 3 **distinct** indices is **good** if `nums[i] == nums[j] == nums[k]`.

The **distance** of a **good** tuple is `abs(i - j) + abs(j - k) + abs(k - i)`, where `abs(x)` denotes the **absolute value** of `x`.

Return an integer denoting the **minimum** possible **distance** of a **good** tuple. If no **good** tuples exist, return `-1`.

## Constraints
- `1 <= n == nums.length <= 10^5`
- `1 <= nums[i] <= n`

## Examples
### Example 1
- **Input:** `nums = [1,2,1,1,3]`
- **Output:** `6`
- **Explanation:** The minimum distance is achieved by the good tuple `(0, 2, 3)`. 

 `(0, 2, 3)` is a good tuple because `nums[0] == nums[2] == nums[3] == 1`. Its distance is `abs(0 - 2) + abs(2 - 3) + abs(3 - 0) = 2 + 1 + 3 = 6`.

### Example 2
- **Input:** `nums = [1,1,2,3,2,1,2]`
- **Output:** `8`
- **Explanation:** The minimum distance is achieved by the good tuple `(2, 4, 6)`. 

 `(2, 4, 6)` is a good tuple because `nums[2] == nums[4] == nums[6] == 2`. Its distance is `abs(2 - 4) + abs(4 - 6) + abs(6 - 2) = 2 + 2 + 4 = 8`.

### Example 3
- **Input:** `nums = [1]`
- **Output:** `-1`
- **Explanation:** There are no good tuples. Therefore, the answer is -1.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Minimum Distance Between Three Equal Elements II**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,2,1,1,3]`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `6`.
4. **Verification:** The minimum distance is achieved by the good tuple `(0, 2, 3)`. 

 `(0, 2, 3)` is a good tuple because `nums[0] == nums[2] == nums[3] == 1`. Its distance is `abs(0 - 2) + abs(2 - 3) + abs(3 - 0) = 2 + 1 + 3 = 6`.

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
    def minimumDistance(self, nums):
        n = len(nums)
        p1 = [-1] * (n + 1)  
        p2 = [-1] * (n + 1) 
        ans = float('inf')
        for i, x in enumerate(nums):
            if p2[x] != -1:
                ans = min(ans, 2 * (i - p2[x]))
            p2[x] = p1[x]
            p1[x] = i
        return -1 if ans == float('inf') else ans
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
- [3740. Minimum Distance Between Three Equal Elements I](../../3501-4000/3740-minimum-distance-between-three-equal-elements-i/)
- [1509. Minimum Difference Between Largest and Smallest Value in Three Moves](../../1501-2000/1509-minimum-difference-between-largest-and-smallest-value-in-three-moves/)
- [3190. Find Minimum Operations to Make All Elements Divisible by Three](../../3001-3500/3190-find-minimum-operations-to-make-all-elements-divisible-by-three/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-distance-between-three-equal-elements-ii/)
