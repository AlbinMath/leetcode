# LeetCode 3509: Maximum Product of Subsequences With an Alternating Sum Equal to K

**LeetCode Problem #3509 — Maximum Product of Subsequences With an Alternating Sum Equal to K**
Solve LeetCode Maximum Product of Subsequences With an Alternating Sum Equal to K using Python and Hash Map. This solution finds the optimal result using Complement Lookup / Hash Table Frequency in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Maximum Product of Subsequences With an Alternating Sum Equal to K |
| LeetCode | #3509 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | Complement Lookup / Hash Table Frequency |
| Data Structure | Dictionary / Hash Map |
| Pattern | Hash Map |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an integer array `nums` and two integers, `k` and `limit`. Your task is to find a non-empty ** subsequence ** of `nums` that:

Has an **alternating sum** equal to `k`. 
 **Maximizes** the product of all its numbers *without the product exceeding* `limit`.

Return the *product* of the numbers in such a subsequence. If no subsequence satisfies the requirements, return -1.

The **alternating sum** of a **0-indexed** array is defined as the **sum** of the elements at **even** indices **minus** the **sum** of the elements at **odd** indices.

## Constraints
- `1 <= nums.length <= 150`
- `0 <= nums[i] <= 12`
- `-10^5 <= k <= 10^5`
- `1 <= limit <= 5000`

## Examples
### Example 1
- **Input:** `nums = [1,2,3], k = 2, limit = 10`
- **Output:** `6`
- **Explanation:** The subsequences with an alternating sum of 2 are: 

 
 `[1, 2, 3]`

 
 Alternating Sum: `1 - 2 + 3 = 2` 
 Product: `1 * 2 * 3 = 6` 
 
 
 `[2]`
 
 Alternating Sum: 2 
 Product: 2 
 
 
 

 The maximum product within the limit is 6.

### Example 2
- **Input:** `nums = [0,2,3], k = -5, limit = 12`
- **Output:** `-1`
- **Explanation:** A subsequence with an alternating sum of exactly -5 does not exist.

### Example 3
- **Input:** `nums = [2,2,3,3], k = 0, limit = 9`
- **Output:** `9`
- **Explanation:** The subsequences with an alternating sum of 0 are: 

 
 `[2, 2]`

 
 Alternating Sum: `2 - 2 = 0` 
 Product: `2 * 2 = 4` 
 
 
 `[3, 3]`
 
 Alternating Sum: `3 - 3 = 0` 
 Product: `3 * 3 = 9` 
 
 
 `[2, 2, 3, 3]`
 
 Alternating Sum: `2 - 2 + 3 - 3 = 0` 
 Product: `2 * 2 * 3 * 3 = 36` 
 
 
 

 The subsequence `[2, 2, 3, 3]` has the greatest product with an alternating sum equal to `k`, but `36 > 9`. The next greatest product is 9, which is within the limit.

## Key Insight
Store previously seen elements or their frequencies in a hash map to achieve instant $O(1)$ lookup rather than nested $O(n^2)$ iterations.

## Approach
To solve **Maximum Product of Subsequences With an Alternating Sum Equal to K**, we observe the problem requirements and utilize the **Dynamic Programming** technique. By maintaining a **DP Table / Array**, we can store elements and their corresponding indices or frequencies. This allows us to look up complements or past values in $O(1)$ time instead of scanning through nested iterations.

## Algorithm
1. Initialize a **DP Table / Array** to record observed values and indices.
2. Iterate through elements, querying the hash map for complementary conditions.
3. Insert the current element into the hash map if no match is found.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,2,3], k = 2, limit = 10`.
2. **Processing Steps:** We apply **Complement Lookup / Hash Table Frequency** using our **Dictionary / Hash Map**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `6`.
4. **Verification:** The subsequences with an alternating sum of 2 are: 

 
 `[1, 2, 3]`

 
 Alternating Sum: `1 - 2 + 3 = 2` 
 Product: `1 * 2 * 3 = 6` 
 
 
 `[2]`
 
 Alternating Sum: 2 
 Product: 2 
 
 
 

 The maximum product within the limit is 6.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(n) — Memory footprint corresponds to auxiliary storage for Dictionary / Hash Map.

## Pattern
**Hash Map**

## Topics
- Hash Table
- Array
- Complement Lookup

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
from typing import List

class Solution:
    def maxProduct(self, nums: List[int], k: int, limit: int) -> int:
        n = len(nums)
        over = limit + 1                  
        if abs(k) > sum(nums):
            return -1

        rem = [0] * (n + 1)                  
        for i in range(n - 1, -1, -1):
            rem[i] = rem[i + 1] + nums[i]

        dp = {}
        for i, x in enumerate(nums):
            add = []
            for (par, s), prods in dp.items():
                ns = s + x if par == 0 else s - x
                if abs(ns - k) > rem[i + 1]: 
                    continue
                np_ = set()
                for p in prods:
                    q = p * x
                    np_.add(q if q <= limit else over)
                if np_:
                    add.append(((par ^ 1, ns), np_))
            if abs(x - k) <= rem[i + 1]:
                add.append(((1, x), {x if x <= limit else over}))
            for key, ps in add:
                if key in dp:
                    dp[key] |= ps
                else:
                    dp[key] = ps

        best = -1
        for par in (0, 1):
            ps = dp.get((par, k))
            if ps:
                good = [p for p in ps if p <= limit]
                if good:
                    best = max(best, max(good))
        return best
```

## Why This Works
By utilizing **Hash Map**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Using the same element twice.
2. Checking the map before inserting elements in the correct order.
3. Inefficient hash functions or unnecessary duplicate key updates.

## Interview Notes
- **Tests:** Hash map usage, complement/frequency lookup, and $O(n)$ time optimization.
- **Follow-up:** Can you solve the problem in $O(1)$ extra space if the input array is sorted?

## Related Problems
- [3915. Maximum Sum of Alternating Subsequence With Distance at Least K](../../3501-4000/3915-maximum-sum-of-alternating-subsequence-with-distance-at-least-k/)
- [3007. Maximum Number That Sum of the Prices Is Less Than or Equal to K](../../3001-3500/3007-maximum-number-that-sum-of-the-prices-is-less-than-or-equal-to-k/)
- [2002. Maximum Product of the Length of Two Palindromic Subsequences](../../2001-2500/2002-maximum-product-of-the-length-of-two-palindromic-subsequences/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/maximum-product-of-subsequences-with-an-alternating-sum-equal-to-k/)
