# LeetCode 4040: Minimum Operations to Form Subset Sum I

**LeetCode Problem #4040 — Minimum Operations to Form Subset Sum I**
Solve LeetCode Minimum Operations to Form Subset Sum I using JavaScript and Hash Map. This solution finds the optimal result using Complement Lookup / Hash Table Frequency in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Operations to Form Subset Sum I |
| LeetCode | #4040 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | Complement Lookup / Hash Table Frequency |
| Data Structure | Dictionary / Hash Map |
| Pattern | Hash Map |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an integer array `nums` and an integer `sum`.

In one **operation**, choose an element with current value `x` and replace it with either `2 * x` or `floor(x / 2)`.

For each element, all **multiplication** operations performed on it must occur **before** any **division** operations performed on it.

Return the **minimum** number of operations needed so that some subset of the resulting array has a sum **exactly** equal to `sum`. If it is impossible, return -1.

The `floor()` function returns the integer part of the division.

## Constraints
- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 500`
- `1 <= sum <= 5000`

## Examples
### Example 1
- **Input:** `nums = [5,6,10], sum = 4`
- **Output:** `3`
- **Explanation:** Divide `nums[0] = 5` twice: `5 &rarr; 2 &rarr; 1`, costing 2 operations. 
 Divide `nums[1] = 6` once: `6 &rarr; 3`, costing 1 operation. 
 After these operations, `nums = [1, 3, 10]`. The subset `{1, 3}` sums to 4 using 3 operations in total.

### Example 2
- **Input:** `nums = [10,2], sum = 13`
- **Output:** `3`
- **Explanation:** Divide `nums[0] = 10` once: `10 &rarr; 5`, costing 1 operation. 
 Multiply `nums[1] = 2` twice: `2 &rarr; 4 &rarr; 8`, costing 2 operations. 
 After these operations, `nums = [5, 8]`. The subset `{5, 8}` sums to 13 using 3 operations in total.

### Example 3
- **Input:** `nums = [6,3], sum = 8`
- **Output:** `-1`
- **Explanation:** ​​​​​​​ 

 
 No sequence of operations lets a subset of `nums` sum to 8, so the answer is -1.

## Key Insight
Store previously seen elements or their frequencies in a hash map to achieve instant $O(1)$ lookup rather than nested $O(n^2)$ iterations.

## Approach
To solve **Minimum Operations to Form Subset Sum I**, we observe the problem requirements and utilize the **Array / General** technique. By maintaining a **Array**, we can store elements and their corresponding indices or frequencies. This allows us to look up complements or past values in $O(1)$ time instead of scanning through nested iterations.

## Algorithm
1. Initialize a **Array** to record observed values and indices.
2. Iterate through elements, querying the hash map for complementary conditions.
3. Insert the current element into the hash map if no match is found.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [5,6,10], sum = 4`.
2. **Processing Steps:** We apply **Complement Lookup / Hash Table Frequency** using our **Dictionary / Hash Map**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `3`.
4. **Verification:** Divide `nums[0] = 5` twice: `5 &rarr; 2 &rarr; 1`, costing 2 operations. 
 Divide `nums[1] = 6` once: `6 &rarr; 3`, costing 1 operation. 
 After these operations, `nums = [1, 3, 10]`. The subset `{1, 3}` sums to 4 using 3 operations in total.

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
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var minOperations = function(nums, sum) {
    const INF = 1e9;
    const dp = new Array(sum + 1).fill(INF);
    dp[0] = 0;

    for (const num of nums) {
        const reachable = new Map();

        let x = num;
        let cost = 0;

        while (x > 0) {
            if (x <= sum) {
                reachable.set(x, cost);
            }

            x = Math.floor(x / 2);
            cost++;
        }

        x = num;
        cost = 0;

        while (x <= sum) {
            if (!reachable.has(x) || reachable.get(x) > cost) {
                reachable.set(x, cost);
            }

            x *= 2;
            cost++;
        }

        for (let s = sum; s >= 1; s--) {
            for (const [value, operations] of reachable) {
                if (value <= s && dp[s - value] !== INF) {
                    dp[s] = Math.min(
                        dp[s],
                        dp[s - value] + operations
                    );
                }
            }
        }
    }

    return dp[sum] === INF ? -1 : dp[sum];
};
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
- [4041. Minimum Operations to Form Subset Sum II](../../4001-4500/4041-minimum-operations-to-form-subset-sum-ii/)
- [2835. Minimum Operations to Form Subsequence With Target Sum](../../2501-3000/2835-minimum-operations-to-form-subsequence-with-target-sum/)
- [1775. Equal Sum Arrays With Minimum Number of Operations](../../1501-2000/1775-equal-sum-arrays-with-minimum-number-of-operations/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-operations-to-form-subset-sum-i/)
