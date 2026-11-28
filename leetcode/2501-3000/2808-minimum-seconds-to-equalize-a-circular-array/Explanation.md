# LeetCode 2808: Minimum Seconds to Equalize a Circular Array

**LeetCode Problem #2808 — Minimum Seconds to Equalize a Circular Array**
Solve LeetCode Minimum Seconds to Equalize a Circular Array using JavaScript and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Seconds to Equalize a Circular Array |
| LeetCode | #2808 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a **0-indexed** array `nums` containing `n` integers.

At each second, you perform the following operation on the array:

For every index `i` in the range `[0, n - 1]`, replace `nums[i]` with either `nums[i]`, `nums[(i - 1 + n) % n]`, or `nums[(i + 1) % n]`.

**Note** that all the elements get replaced simultaneously.

Return *the **minimum** number of seconds needed to make all elements in the array* `nums` *equal*.

## Constraints
- `1 <= n == nums.length <= 10^5`
- `1 <= nums[i] <= 10^9`

## Examples
### Example 1
- **Input:** `nums = [1,2,1,2]`
- **Output:** `1`
- **Explanation:** We can equalize the array in 1 second in the following way:
- At 1^st second, replace values at each index with [nums[3],nums[1],nums[3],nums[3]]. After replacement, nums = [2,2,2,2].
It can be proven that 1 second is the minimum amount of seconds needed for equalizing the array.

### Example 2
- **Input:** `nums = [2,1,3,3,2]`
- **Output:** `2`
- **Explanation:** We can equalize the array in 2 seconds in the following way:
- At 1^st second, replace values at each index with [nums[0],nums[2],nums[2],nums[2],nums[3]]. After replacement, nums = [2,3,3,3,3].
- At 2^nd second, replace values at each index with [nums[1],nums[1],nums[2],nums[3],nums[4]]. After replacement, nums = [3,3,3,3,3].
It can be proven that 2 seconds is the minimum amount of seconds needed for equalizing the array.

### Example 3
- **Input:** `nums = [5,5,5,5]`
- **Output:** `0`
- **Explanation:** We don't need to perform any operations as all elements in the initial array are the same.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Minimum Seconds to Equalize a Circular Array**, we observe the problem requirements and utilize the **Array / General** technique. By maintaining a **Array**, we can store elements and their corresponding indices or frequencies. This allows us to look up complements or past values in $O(1)$ time instead of scanning through nested iterations.

## Algorithm
1. Initialize a **Array** to record observed values and indices.
2. Iterate through elements, querying the hash map for complementary conditions.
3. Insert the current element into the hash map if no match is found.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,2,1,2]`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `1`.
4. **Verification:** We can equalize the array in 1 second in the following way:
- At 1^st second, replace values at each index with [nums[3],nums[1],nums[3],nums[3]]. After replacement, nums = [2,2,2,2].
It can be proven that 1 second is the minimum amount of seconds needed for equalizing the array.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Array.

## Pattern
**Array / General**

## Topics
- Array

## Language
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var minimumSeconds = function(nums) {
    let n = nums.length;
    let map = new Map();

    for (let i = 0; i < n; i++) {
        if (!map.has(nums[i])) {
            map.set(nums[i], []);
        }

        map.get(nums[i]).push(i);
    }

    let ans = Infinity;
    for (let indices of map.values()) {
        let maxGap = 0;

        for (let i = 0; i < indices.length; i++) {
            let next = indices[(i + 1) % indices.length];

            let gap = (next - indices[i] + n) % n;

            if (gap === 0) {
                gap = n;
            }

            maxGap = Math.max(maxGap, gap);
        }

        ans = Math.min(ans, Math.floor(maxGap / 2));
    }

    return ans;
};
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
- [3139. Minimum Cost to Equalize Array](../../3001-3500/3139-minimum-cost-to-equalize-array/)
- [3674. Minimum Operations to Equalize Array](../../3501-4000/3674-minimum-operations-to-equalize-array/)
- [3776. Minimum Moves to Balance Circular Array](../../3501-4000/3776-minimum-moves-to-balance-circular-array/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-seconds-to-equalize-a-circular-array/)
