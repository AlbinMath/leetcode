# LeetCode 2525: Categorize Box According to Criteria

**LeetCode Problem #2525 — Categorize Box According to Criteria**
Solve LeetCode Categorize Box According to Criteria using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Categorize Box According to Criteria |
| LeetCode | #2525 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
Given four integers `length`, `width`, `height`, and `mass`, representing the dimensions and mass of a box, respectively, return *a string representing the **category** of the box*.

The box is `"Bulky"` if:

**Any** of the dimensions of the box is greater or equal to `10^4`. 
 Or, the **volume** of the box is greater or equal to `10^9`. 
 
 
 If the mass of the box is greater or equal to `100`, it is `"Heavy".` 
 If the box is both `"Bulky"` and `"Heavy"`, then its category is `"Both"`. 
 If the box is neither `"Bulky"` nor `"Heavy"`, then its category is `"Neither"`. 
 If the box is `"Bulky"` but not `"Heavy"`, then its category is `"Bulky"`. 
 If the box is `"Heavy"` but not `"Bulky"`, then its category is `"Heavy"`.

**Note** that the volume of the box is the product of its length, width and height.

## Constraints
- `1 <= length, width, height <= 10^5`
- `1 <= mass <= 10^3`

## Examples
### Example 1
- **Input:** `length = 1000, width = 35, height = 700, mass = 300`
- **Output:** `"Heavy"`
- **Explanation:** None of the dimensions of the box is greater or equal to 10^4. 
Its volume = 24500000 <= 10^9. So it cannot be categorized as "Bulky".
However mass >= 100, so the box is "Heavy".
Since the box is not "Bulky" but "Heavy", we return "Heavy".

### Example 2
- **Input:** `length = 200, width = 50, height = 800, mass = 50`
- **Output:** `"Neither"`
- **Explanation:** None of the dimensions of the box is greater or equal to 10^4.
Its volume = 8 * 10^6 <= 10^9. So it cannot be categorized as "Bulky".
Its mass is also less than 100, so it cannot be categorized as "Heavy" either. 
Since its neither of the two above categories, we return "Neither".

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Categorize Box According to Criteria**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `length = 1000, width = 35, height = 700, mass = 300`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `"Heavy"`.
4. **Verification:** None of the dimensions of the box is greater or equal to 10^4. 
Its volume = 24500000 <= 10^9. So it cannot be categorized as "Bulky".
However mass >= 100, so the box is "Heavy".
Since the box is not "Bulky" but "Heavy", we return "Heavy".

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
    def categorizeBox(self, length: int, width: int, height: int, mass: int) -> str:
        bulky = max(length, width, height) >= 10**4 or length * width * height >= 10**9
        heavy = mass >= 100
        if bulky and heavy:
            return "Both"
        if bulky:
            return "Bulky"
        if heavy:
            return "Heavy"
        return "Neither"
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
- [1263. Minimum Moves to Move a Box to Their Target Location](../../1001-1500/1263-minimum-moves-to-move-a-box-to-their-target-location/)
- [1742. Maximum Number of Balls in a Box](../../1501-2000/1742-maximum-number-of-balls-in-a-box/)
- [1769. Minimum Number of Operations to Move All Balls to Each Box](../../1501-2000/1769-minimum-number-of-operations-to-move-all-balls-to-each-box/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/categorize-box-according-to-criteria/)
