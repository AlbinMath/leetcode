# LeetCode 3516: Find Closest Person

**LeetCode Problem #3516 — Find Closest Person**
Solve LeetCode Find Closest Person using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Find Closest Person |
| LeetCode | #3516 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given three integers x , y , and z , representing the positions of three people on a number line:

x is the position of Person 1. 
 y is the position of Person 2. 
 z is the position of Person 3, who does **not** move.

Both Person 1 and Person 2 move toward Person 3 at the **same** speed.

Determine which person reaches Person 3 **first**:

Return 1 if Person 1 arrives first. 
 Return 2 if Person 2 arrives first. 
 Return 0 if both arrive at the **same** time.

Return the result accordingly.

## Constraints
- `1 <= x, y, z <= 100`

## Examples
### Example 1
- **Input:** `x = 2, y = 7, z = 4`
- **Output:** `1`
- **Explanation:** Person 1 is at position 2 and can reach Person 3 (at position 4) in 2 steps. 
 Person 2 is at position 7 and can reach Person 3 in 3 steps. 
 

 Since Person 1 reaches Person 3 first, the output is 1.

### Example 2
- **Input:** `x = 2, y = 5, z = 6`
- **Output:** `2`
- **Explanation:** Person 1 is at position 2 and can reach Person 3 (at position 6) in 4 steps. 
 Person 2 is at position 5 and can reach Person 3 in 1 step. 
 

 Since Person 2 reaches Person 3 first, the output is 2.

### Example 3
- **Input:** `x = 1, y = 5, z = 3`
- **Output:** `0`
- **Explanation:** Person 1 is at position 1 and can reach Person 3 (at position 3) in 2 steps. 
 Person 2 is at position 5 and can reach Person 3 in 2 steps. 
 

 Since both Person 1 and Person 2 reach Person 3 at the same time, the output is 0.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Find Closest Person**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `x = 2, y = 7, z = 4`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `1`.
4. **Verification:** Person 1 is at position 2 and can reach Person 3 (at position 4) in 2 steps. 
 Person 2 is at position 7 and can reach Person 3 in 3 steps. 
 

 Since Person 1 reaches Person 3 first, the output is 1.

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
    def findClosest(self, x: int, y: int, z: int) -> int:
        a, b = abs(x - z), abs(y - z)
        if a < b:
            return 1
        if b < a:
            return 2
        return 0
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
- [564. Find the Closest Palindrome](../../0501-1000/0564-find-the-closest-palindrome/)
- [658. Find K Closest Elements](../../0501-1000/0658-find-k-closest-elements/)
- [1521. Find a Value of a Mysterious Function Closest to Target](../../1501-2000/1521-find-a-value-of-a-mysterious-function-closest-to-target/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/find-closest-person/)
