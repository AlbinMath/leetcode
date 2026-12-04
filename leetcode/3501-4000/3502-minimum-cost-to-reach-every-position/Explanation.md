# LeetCode 3502: Minimum Cost to Reach Every Position

**LeetCode Problem #3502 — Minimum Cost to Reach Every Position**
Solve LeetCode Minimum Cost to Reach Every Position using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Cost to Reach Every Position |
| LeetCode | #3502 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array cost of size n . You are currently at position n (at the end of the line) in a line of n + 1 people (numbered from 0 to n ).

You wish to move forward in the line, but each person in front of you charges a specific amount to **swap** places. The cost to swap with person i is given by cost[i] .

You are allowed to swap places with people as follows:

If they are in front of you, you **must** pay them cost[i] to swap with them. 
 If they are behind you, they can swap with you for free.

Return an array `answer` of size `n`, where `answer[i]` is the minimum total cost to reach each position `i` in the line .

## Constraints
- `1 <= n == cost.length <= 100`
- `1 <= cost[i] <= 100`

## Examples
### Example 1
- **Input:** `cost = [5,3,4,1,3,2]`
- **Output:** `[5,3,3,1,1,1]`
- **Explanation:** We can get to each position in the following way: 

 
 `i = 0`. We can swap with person 0 for a cost of 5. 
 ` i = 1`. We can swap with person 1 for a cost of 3. 
 `i = 2`. We can swap with person 1 for a cost of 3, then swap with person 2 for free. 
 `i = 3`. We can swap with person 3 for a cost of 1. 
 `i = 4`. We can swap with person 3 for a cost of 1, then swap with person 4 for free. 
 `i = 5`. We can swap with person 3 for a cost of 1, then swap with person 5 for free.

### Example 2
- **Input:** `cost = [1,2,4,6,7]`
- **Output:** `[1,1,1,1,1]`
- **Explanation:** We can swap with person 0 for a cost of 1, then we will be able to reach any position `i` for free.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Minimum Cost to Reach Every Position**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `cost = [5,3,4,1,3,2]`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `[5,3,3,1,1,1]`.
4. **Verification:** We can get to each position in the following way: 

 
 `i = 0`. We can swap with person 0 for a cost of 5. 
 ` i = 1`. We can swap with person 1 for a cost of 3. 
 `i = 2`. We can swap with person 1 for a cost of 3, then swap with person 2 for free. 
 `i = 3`. We can swap with person 3 for a cost of 1. 
 `i = 4`. We can swap with person 3 for a cost of 1, then swap with person 4 for free. 
 `i = 5`. We can swap with person 3 for a cost of 1, then swap with person 5 for free.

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
from typing import List

class Solution:
    def minCosts(self, cost: List[int]) -> List[int]:
        res = []
        cur = float('inf')
        for c in cost:
            cur = min(cur, c)
            res.append(cur)
        return res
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
- [1217. Minimum Cost to Move Chips to The Same Position](../../1001-1500/1217-minimum-cost-to-move-chips-to-the-same-position/)
- [1928. Minimum Cost to Reach Destination in Time](../../1501-2000/1928-minimum-cost-to-reach-destination-in-time/)
- [2400. Number of Ways to Reach a Position After Exactly k Steps](../../2001-2500/2400-number-of-ways-to-reach-a-position-after-exactly-k-steps/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-cost-to-reach-every-position/)
