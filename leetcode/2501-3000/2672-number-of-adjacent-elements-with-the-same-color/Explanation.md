# LeetCode 2672: Number of Adjacent Elements With the Same Color

**LeetCode Problem #2672 — Number of Adjacent Elements With the Same Color**
Solve LeetCode Number of Adjacent Elements With the Same Color using Python and Two Pointers. This solution finds the optimal result using Two Pointer Convergence & Scanning in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Number of Adjacent Elements With the Same Color |
| LeetCode | #2672 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | Two Pointer Convergence & Scanning |
| Data Structure | Array |
| Pattern | Two Pointers |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer `n` representing an array `colors` of length `n` where all elements are set to 0's meaning **uncolored**. You are also given a 2D integer array `queries` where `queries[i] = [index_i, color_i]`. For the `i^th` **query**:

Set `colors[index_i]` to `color_i`. 
 Count the number of adjacent pairs in `colors` which have the same color (regardless of `color_i`).

Return an array `answer` of the same length as `queries` where `answer[i]` is the answer to the `i^th` query.

## Constraints
- `1 <= n <= 10^5`
- `1 <= queries.length <= 10^5`
- `queries[i].length == 2`
- `0 <= index_i <= n - 1`
- `1 <= color_i <= 10^5`

## Examples
### Example 1
- **Input:** `n = 4, queries = [[0,2],[1,2],[3,1],[1,1],[2,1]]`
- **Output:** `[0,1,1,0,2]`
- **Explanation:** Initially array colors = [0,0,0,0], where 0 denotes uncolored elements of the array. 
 After the 1^st query colors = [2,0,0,0]. The count of adjacent pairs with the same color is 0. 
 After the 2^nd query colors = [2,2,0,0]. The count of adjacent pairs with the same color is 1. 
 After the 3^rd query colors = [2,2,0,1]. The count of adjacent pairs with the same color is 1. 
 After the 4^th query colors = [2,1,0,1]. The count of adjacent pairs with the same color is 0. 
 After the 5^th query colors = [2,1,1,1]. The count of adjacent pairs with the same color is 2.

### Example 2
- **Input:** `n = 1, queries = [[0,100000]]`
- **Output:** `[0]`
- **Explanation:** After the 1^st query colors = [100000]. The count of adjacent pairs with the same color is 0.

## Key Insight
Use two pointers moving toward each other or in parallel to process elements in a single pass without quadratic nested loops.

## Approach
To solve **Number of Adjacent Elements With the Same Color**, we observe the problem requirements and utilize the **Array / General** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 4, queries = [[0,2],[1,2],[3,1],[1,1],[2,1]]`.
2. **Processing Steps:** We apply **Two Pointer Convergence & Scanning** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `[0,1,1,0,2]`.
4. **Verification:** Initially array colors = [0,0,0,0], where 0 denotes uncolored elements of the array. 
 After the 1^st query colors = [2,0,0,0]. The count of adjacent pairs with the same color is 0. 
 After the 2^nd query colors = [2,2,0,0]. The count of adjacent pairs with the same color is 1. 
 After the 3^rd query colors = [2,2,0,1]. The count of adjacent pairs with the same color is 1. 
 After the 4^th query colors = [2,1,0,1]. The count of adjacent pairs with the same color is 0. 
 After the 5^th query colors = [2,1,1,1]. The count of adjacent pairs with the same color is 2.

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
from typing import List

class Solution:
    def colorTheArray(self, n: int, queries: List[List[int]]) -> List[int]:
        colors = [0] * n
        count = 0
        res = []
        for i, c in queries:
            old = colors[i]
            if old != 0:
                if i > 0 and colors[i - 1] == old:
                    count -= 1
                if i < n - 1 and colors[i + 1] == old:
                    count -= 1
            colors[i] = c
            if i > 0 and colors[i - 1] == c:
                count += 1
            if i < n - 1 and colors[i + 1] == c:
                count += 1
            res.append(count)
        return res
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
- [3405. Count the Number of Arrays with K Matching Adjacent Elements](../../3001-3500/3405-count-the-number-of-arrays-with-k-matching-adjacent-elements/)
- [1269. Number of Ways to Stay in the Same Place After Some Steps](../../1001-1500/1269-number-of-ways-to-stay-in-the-same-place-after-some-steps/)
- [1467. Probability of a Two Boxes Having The Same Number of Distinct Balls](../../1001-1500/1467-probability-of-a-two-boxes-having-the-same-number-of-distinct-balls/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/number-of-adjacent-elements-with-the-same-color/)
