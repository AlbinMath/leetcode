# LeetCode 3783: Mirror Distance of an Integer

**LeetCode Problem #3783 — Mirror Distance of an Integer**
Solve LeetCode Mirror Distance of an Integer using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Mirror Distance of an Integer |
| LeetCode | #3783 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer `n`.

Define its **mirror distance** as: `abs(n - reverse(n))`​​​​​​​ where `reverse(n)` is the integer formed by reversing the digits of `n`.

Return an integer denoting the mirror distance of `n`​​​​​​​.

`abs(x)` denotes the absolute value of `x`.

## Constraints
- `1 <= n <= 10^9`

## Examples
### Example 1
- **Input:** `n = 25`
- **Output:** `27`
- **Explanation:** `reverse(25) = 52`. 
 Thus, the answer is `abs(25 - 52) = 27`.

### Example 2
- **Input:** `n = 10`
- **Output:** `9`
- **Explanation:** `reverse(10) = 01` which is 1. 
 Thus, the answer is `abs(10 - 1) = 9`.

### Example 3
- **Input:** `n = 7`
- **Output:** `0`
- **Explanation:** `reverse(7) = 7`. 
 Thus, the answer is `abs(7 - 7) = 0`.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Mirror Distance of an Integer**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 25`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `27`.
4. **Verification:** `reverse(25) = 52`. 
 Thus, the answer is `abs(25 - 52) = 27`.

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
    def mirrorDistance(self, n: int) -> int:
        return abs(n - int(str(n)[::-1]))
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
- [3761. Minimum Absolute Distance Between Mirror Pairs](../../3501-4000/3761-minimum-absolute-distance-between-mirror-pairs/)
- [3889. Mirror Frequency Distance](../../3501-4000/3889-mirror-frequency-distance/)
- [7. Reverse Integer](../../0001-0500/0007-reverse-integer/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/mirror-distance-of-an-integer/)
