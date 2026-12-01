# LeetCode 3783: Mirror Distance of an Integer

**LeetCode Problem #3783 — Mirror Distance of an Integer**
Solve LeetCode Mirror Distance of an Integer using Python and Hash Map. This solution finds the optimal result using Complement Lookup / Hash Table Frequency in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Mirror Distance of an Integer |
| LeetCode | #3783 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | Complement Lookup / Hash Table Frequency |
| Data Structure | Dictionary / Hash Map |
| Pattern | Hash Map |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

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
Store previously seen elements or their frequencies in a hash map to achieve instant $O(1)$ lookup rather than nested $O(n^2)$ iterations.

## Approach
To solve **Mirror Distance of an Integer**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 25`.
2. **Processing Steps:** We apply **Complement Lookup / Hash Table Frequency** using our **Dictionary / Hash Map**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `27`.
4. **Verification:** `reverse(25) = 52`. 
 Thus, the answer is `abs(25 - 52) = 27`.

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
class Solution:
    def mirrorDistance(self, n: int) -> int:
        return abs(n - int(str(n)[::-1]))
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
- [3761. Minimum Absolute Distance Between Mirror Pairs](../../3501-4000/3761-minimum-absolute-distance-between-mirror-pairs/)
- [3889. Mirror Frequency Distance](../../3501-4000/3889-mirror-frequency-distance/)
- [858. Mirror Reflection](../../0501-1000/0858-mirror-reflection/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/mirror-distance-of-an-integer/)
