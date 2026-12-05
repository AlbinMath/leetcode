# LeetCode 3562: Maximum Profit from Trading Stocks with Discounts

**LeetCode Problem #3562 — Maximum Profit from Trading Stocks with Discounts**
Solve LeetCode Maximum Profit from Trading Stocks with Discounts using Python and Tree & Graph. This solution finds the optimal result using Depth-First Search (DFS) / Breadth-First Search (BFS) in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Maximum Profit from Trading Stocks with Discounts |
| LeetCode | #3562 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | Depth-First Search (DFS) / Breadth-First Search (BFS) |
| Data Structure | Tree / Graph / Grid |
| Pattern | Tree & Graph |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an integer `n`, representing the number of employees in a company. Each employee is assigned a unique ID from 1 to `n`, and employee 1 is the CEO, is the direct or indirect boss of every employee. You are given two **1-based **integer arrays, `present` and `future`, each of length `n`, where:

`present[i]` represents the **current** price at which the `i^th` employee can buy a stock today. 
 `future[i]` represents the **expected** price at which the `i^th` employee can sell the stock tomorrow.

The company's hierarchy is represented by a 2D integer array `hierarchy`, where `hierarchy[i] = [u_i, v_i]` means that employee `u_i` is the direct boss of employee `v_i`.

Additionally, you have an integer `budget` representing the total funds available for investment.

However, the company has a discount policy: if an employee's direct boss purchases their own stock, then the employee can buy their stock at **half** the original price (`floor(present[v] / 2)`).

Return the **maximum** profit that can be achieved without exceeding the given budget.

**Note:**

You may buy each stock at most **once**. 
 You **cannot** use any profit earned from future stock prices to fund additional investments and must buy only from `budget`.

## Constraints
- `1 <= n <= 160`
- `present.length, future.length == n`
- `1 <= present[i], future[i] <= 50`
- `hierarchy.length == n - 1`
- `hierarchy[i] == [u_i, v_i]`
- `1 <= u_i, v_i <= n`
- `u_i != v_i`
- `1 <= budget <= 160`
- There are no duplicate edges.
- Employee 1 is the direct or indirect boss of every employee.
- The input graph `hierarchy `is **guaranteed** to have no cycles.

## Examples
### Example 1
- **Input:** `n = 2, present = [1,2], future = [4,3], hierarchy = [[1,2]], budget = 3`
- **Output:** `5`
- **Explanation:** Employee 1 buys the stock at price 1 and earns a profit of `4 - 1 = 3`. 
 Since Employee 1 is the direct boss of Employee 2, Employee 2 gets a discounted price of `floor(2 / 2) = 1`. 
 Employee 2 buys the stock at price 1 and earns a profit of `3 - 1 = 2`. 
 The total buying cost is `1 + 1 = 2 <= budget`. Thus, the maximum total profit achieved is `3 + 2 = 5`.

### Example 2
- **Input:** `n = 2, present = [3,4], future = [5,8], hierarchy = [[1,2]], budget = 4`
- **Output:** `4`
- **Explanation:** Employee 2 buys the stock at price 4 and earns a profit of `8 - 4 = 4`. 
 Since both employees cannot buy together, the maximum profit is 4.

### Example 3
- **Input:** `n = 3, present = [4,6,8], future = [7,9,11], hierarchy = [[1,2],[1,3]], budget = 10`
- **Output:** `10`
- **Explanation:** Employee 1 buys the stock at price 4 and earns a profit of `7 - 4 = 3`. 
 Employee 3 would get a discounted price of `floor(8 / 2) = 4` and earns a profit of `11 - 4 = 7`. 
 Employee 1 and Employee 3 buy their stocks at a total cost of `4 + 4 = 8 <= budget`. Thus, the maximum total profit achieved is `3 + 7 = 10`.

### Example 4
- **Input:** `n = 3, present = [5,2,3], future = [8,5,6], hierarchy = [[1,2],[2,3]], budget = 7`
- **Output:** `12`
- **Explanation:** Employee 1 buys the stock at price 5 and earns a profit of `8 - 5 = 3`. 
 Employee 2 would get a discounted price of `floor(2 / 2) = 1` and earns a profit of `5 - 1 = 4`. 
 Employee 3 would get a discounted price of `floor(3 / 2) = 1` and earns a profit of `6 - 1 = 5`. 
 The total cost becomes `5 + 1 + 1 = 7 <= budget`. Thus, the maximum total profit achieved is `3 + 4 + 5 = 12`.

## Key Insight
Leverage **Tree & Graph** with **Tree / Graph / Grid** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Maximum Profit from Trading Stocks with Discounts**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 2, present = [1,2], future = [4,3], hierarchy = [[1,2]], budget = 3`.
2. **Processing Steps:** We apply **Depth-First Search (DFS) / Breadth-First Search (BFS)** using our **Tree / Graph / Grid**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `5`.
4. **Verification:** Employee 1 buys the stock at price 1 and earns a profit of `4 - 1 = 3`. 
 Since Employee 1 is the direct boss of Employee 2, Employee 2 gets a discounted price of `floor(2 / 2) = 1`. 
 Employee 2 buys the stock at price 1 and earns a profit of `3 - 1 = 2`. 
 The total buying cost is `1 + 1 = 2 <= budget`. Thus, the maximum total profit achieved is `3 + 2 = 5`.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(n) — Memory footprint corresponds to auxiliary storage for Tree / Graph / Grid.

## Pattern
**Tree & Graph**

## Topics
- Tree
- Graph
- DFS
- BFS

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
import sys

class Solution:
    def maxProfit(self, n, present, future, hierarchy, budget):
        sys.setrecursionlimit(10000)
        children = [[] for _ in range(n + 1)]
        for u, v in hierarchy:
            children[u].append(v)

        def merge(A, B):
            C = [0] * (budget + 1)
            for i in range(budget + 1):
                if A[i] == 0 and i > 0 and A[i] == A[i - 1] and False:
                    pass
                ai = A[i]
                for j in range(budget + 1 - i):
                    val = ai + B[j]
                    if val > C[i + j]:
                        C[i + j] = val
            return C

        def dfs(u):
            skipC = [0] * (budget + 1)
            buyC = [0] * (budget + 1)
            for c in children[u]:
                dc = dfs(c)
                skipC = merge(skipC, dc[0])
                buyC = merge(buyC, dc[1])

            res = [None, None]
            for p in range(2):
                cost = present[u - 1] if p == 0 else present[u - 1] // 2
                profit = future[u - 1] - cost
                arr = skipC[:]
                for b in range(cost, budget + 1):
                    cand = buyC[b - cost] + profit
                    if cand > arr[b]:
                        arr[b] = cand
                res[p] = arr
            return res

        return dfs(1)[0][budget]
```

## Why This Works
By utilizing **Tree & Graph**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [3530. Maximum Profit from Valid Topological Order in DAG](../../3501-4000/3530-maximum-profit-from-valid-topological-order-in-dag/)
- [1235. Maximum Profit in Job Scheduling](../../1001-1500/1235-maximum-profit-in-job-scheduling/)
- [1599. Maximum Profit of Operating a Centennial Wheel](../../1501-2000/1599-maximum-profit-of-operating-a-centennial-wheel/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/maximum-profit-from-trading-stocks-with-discounts/)
