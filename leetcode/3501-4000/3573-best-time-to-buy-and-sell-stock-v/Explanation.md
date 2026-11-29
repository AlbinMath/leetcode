# LeetCode 3573: Best Time to Buy and Sell Stock V

**LeetCode Problem #3573 — Best Time to Buy and Sell Stock V**
Solve LeetCode Best Time to Buy and Sell Stock V using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Best Time to Buy and Sell Stock V |
| LeetCode | #3573 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `prices` where `prices[i]` is the price of a stock in dollars on the `i^th` day, and an integer `k`.

You are allowed to make at most `k` transactions, where each transaction can be either of the following:

**Normal transaction**: Buy on day `i`, then sell on a later day `j` where `i < j`. You profit `prices[j] - prices[i]`.

**Short selling transaction**: Sell on day `i`, then buy back on a later day `j` where `i < j`. You profit `prices[i] - prices[j]`.

**Note** that you must complete each transaction before starting another. Additionally, you can't buy or sell on the same day you are selling or buying back as part of a previous transaction.

Return the **maximum** total profit you can earn by making **at most** `k` transactions.

## Constraints
- `2 <= prices.length <= 10^3`
- `1 <= prices[i] <= 10^9`
- `1 <= k <= prices.length / 2`

## Examples
### Example 1
- **Input:** `prices = [1,7,9,8,2], k = 2`
- **Output:** `14`
- **Explanation:** We can make $14 of profit through 2 transactions:

 
 A normal transaction: buy the stock on day 0 for $1 then sell it on day 2 for $9. 
 A short selling transaction: sell the stock on day 3 for $8 then buy back on day 4 for $2.

### Example 2
- **Input:** `prices = [12,16,19,19,8,1,19,13,9], k = 3`
- **Output:** `36`
- **Explanation:** We can make $36 of profit through 3 transactions:

 
 A normal transaction: buy the stock on day 0 for $12 then sell it on day 2 for $19. 
 A short selling transaction: sell the stock on day 3 for $19 then buy back on day 4 for $8. 
 A normal transaction: buy the stock on day 5 for $1 then sell it on day 6 for $19.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Best Time to Buy and Sell Stock V**, we observe the problem requirements and utilize the **Array / General** technique. We decompose the problem into overlapping subproblems using a **Array**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `prices = [1,7,9,8,2], k = 2`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `14`.
4. **Verification:** We can make $14 of profit through 2 transactions:

 
 A normal transaction: buy the stock on day 0 for $1 then sell it on day 2 for $9. 
 A short selling transaction: sell the stock on day 3 for $8 then buy back on day 4 for $2.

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
    def maximumProfit(self, prices, k):
        NEG = float('-inf')
        dp = [[NEG] * 3 for _ in range(k + 1)]
        dp[0][0] = 0

        for p in prices:
            for j in range(k, 0, -1):
                dp[j][1] = max(dp[j][1], dp[j - 1][0] - p)
                dp[j][2] = max(dp[j][2], dp[j - 1][0] + p)
            for j in range(k, -1, -1):
                dp[j][0] = max(dp[j][0], dp[j][1] + p, dp[j][2] - p)

        return max(dp[j][0] for j in range(k + 1))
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
- [121. Best Time to Buy and Sell Stock](../../0001-0500/0121-best-time-to-buy-and-sell-stock/)
- [122. Best Time to Buy and Sell Stock II](../../0001-0500/0122-best-time-to-buy-and-sell-stock-ii/)
- [123. Best Time to Buy and Sell Stock III](../../0001-0500/0123-best-time-to-buy-and-sell-stock-iii/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-v/)
