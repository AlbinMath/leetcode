# LeetCode 4119: Minimum Set Bits in a Valid Integer

**LeetCode Problem #4119 — Minimum Set Bits in a Valid Integer**
Solve LeetCode Minimum Set Bits in a Valid Integer using Python and Bit Manipulation. This solution finds the optimal result using Bitwise Masking & Bit Shift in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Set Bits in a Valid Integer |
| LeetCode | #4119 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | Bitwise Masking & Bit Shift |
| Data Structure | Integer Bitmask |
| Pattern | Bit Manipulation |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `nums` of length `n` and an integer `k`.

Let `x_1, x_2, ..., x_n-k+1` denote the **bitwise AND** of each ** subarray ** of length `k` in `nums`, in order from left to right.

A positive integer `y` is called **valid** if `(y & x_i) != 0` for every `1 <= i <= n - k + 1`.

Return the **minimum** number of ** set bits ** in any **valid** integer `y`. If no valid integer exists, return -1.

## Constraints
- `1 <= n == nums.length <= 10^5`
- `1 <= k <= n`
- `0 <= nums[i] <= 10^5`

## Examples
### Example 1
- **Input:** `nums = [6,7,3], k = 2`
- **Output:** `1`
- **Explanation:** The two subarrays of length `k = 2` are `[6, 7]` and `[7, 3]`. 
 Their bitwise ANDs are `x_1 = 6 & 7 = 6` and `x_2 = 7 & 3 = 3`. 
 `y = 2` is valid, since `2 & 6 = 2` and `2 & 3 = 2`, both non-zero. 
 `y = 2` has 1 set bit (`"010"`), so the answer is 1.

### Example 2
- **Input:** `nums = [3,5,12], k = 1`
- **Output:** `2`
- **Explanation:** Since `k = 1`, each subarray has one element, so `x_1 = 3`, `x_2 = 5`, and `x_3 = 12`. 
 `y = 9` is valid, since `9 & 3 = 1`, `9 & 5 = 1`, and `9 & 12 = 8`, all non-zero. 
 `y = 9` has 2 set bits (`"1001"`), so the answer is 2.

### Example 3
- **Input:** `nums = [2,1], k = 2`
- **Output:** `-1`
- **Explanation:** The only subarray of length `k = 2` is `[2, 1]`, with bitwise AND `x_1 = 2 & 1 = 0`. 
 Since `x_1 = 0`, no `y` is valid. Thus, the answer is -1.

## Key Insight
Leverage **Bit Manipulation** with **Integer Bitmask** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Minimum Set Bits in a Valid Integer**, we observe the problem requirements and utilize the **Bit Manipulation** technique. We employ bitwise operations (`&`, `|`, `^`, `~`, `<<`, `>>`) to directly manipulate bits in constant time without allocating dynamic auxiliary structures.

## Algorithm
1. Apply bitwise masks or shift operators.
2. Accumulate bitwise state to determine final output.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [6,7,3], k = 2`.
2. **Processing Steps:** We apply **Bitwise Masking & Bit Shift** using our **Integer Bitmask**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `1`.
4. **Verification:** The two subarrays of length `k = 2` are `[6, 7]` and `[7, 3]`. 
 Their bitwise ANDs are `x_1 = 6 & 7 = 6` and `x_2 = 7 & 3 = 3`. 
 `y = 2` is valid, since `2 & 6 = 2` and `2 & 3 = 2`, both non-zero. 
 `y = 2` has 1 set bit (`"010"`), so the answer is 1.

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
import numpy as np

class Solution:
    def minSetBits(self, nums, k):
        n = len(nums)
        B = 17
        arr = np.array(nums, dtype=np.int64)
        m = n - k + 1
        xs = np.zeros(m, dtype=np.int64)
        for b in range(B):
            bits = (arr >> b) & 1
            pre = np.concatenate(([0], np.cumsum(bits)))
            xs |= ((pre[k:] - pre[:-k]) == k).astype(np.int64) << b
        if (xs == 0).any():
            return -1

        size = 1 << B
        sub = np.zeros(size, dtype=bool)
        sub[xs] = True
        for b in range(B):
            v = sub.reshape(-1, 2, 1 << b)
            v[:, 1, :] |= v[:, 0, :]

        valid = ~sub[::-1]
        valid[0] = False  # y must be positive

        idx = np.arange(size, dtype=np.int64)
        pc = np.zeros(size, dtype=np.int64)
        for b in range(B):
            pc += (idx >> b) & 1

        cand = pc[valid]
        return int(cand.min()) if cand.size else -1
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
- [1505. Minimum Possible Integer After at Most K Adjacent Swaps On Digits](../../1501-2000/1505-minimum-possible-integer-after-at-most-k-adjacent-swaps-on-digits/)
- [2457. Minimum Addition to Make Integer Beautiful](../../2001-2500/2457-minimum-addition-to-make-integer-beautiful/)
- [2571. Minimum Operations to Reduce an Integer to 0](../../2501-3000/2571-minimum-operations-to-reduce-an-integer-to-0/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-set-bits-in-a-valid-integer/)
