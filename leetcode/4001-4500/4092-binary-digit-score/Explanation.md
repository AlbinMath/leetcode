# LeetCode 4092: Binary Digit Score

**LeetCode Problem #4092 — Binary Digit Score**
Solve LeetCode Binary Digit Score using Python and Hash Map. This solution finds the optimal result using Complement Lookup / Hash Table Frequency in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Binary Digit Score |
| LeetCode | #4092 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | Complement Lookup / Hash Table Frequency |
| Data Structure | Dictionary / Hash Map |
| Pattern | Hash Map |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given two integers `a` and `b`.

Let `s1` and `s2` be the number of ** set bits ** in the binary representations of `a` and `b`, respectively.

The **score** of these integers is defined as follows:

If `s1 >= s2`, the score is `s1 * s2`. 
 Otherwise, the score is `s2 / s1` using integer division.

Return an integer representing the score of `a` and `b`.

## Constraints
- `1 <= a, b <= 100`

## Examples
### Example 1
- **Input:** `a = 14, b = 6`
- **Output:** `6`
- **Explanation:** The binary representation of `a = 14` is `"1110"`, so `s1 = 3`. 
 The binary representation of `b = 6` is `"110"`, so `s2 = 2`. 
 Since `s1 > s2`, the score of `a` and `b` is `s1 * s2 = 3 * 2 = 6`.

### Example 2
- **Input:** `a = 5, b = 15`
- **Output:** `2`
- **Explanation:** The binary representation of `a = 5` is `"101"`, so `s1 = 2`. 
 The binary representation of `b = 15` is `"1111"`, so `s2 = 4`. 
 Since `s1 < s2`, the score of `a` and `b` is `s2 / s1 = 4 / 2 = 2`.

### Example 3
- **Input:** `a = 10, b = 12`
- **Output:** `4`
- **Explanation:** The binary representation of `a = 10` is `"1010"`, so `s1 = 2`. 
 The binary representation of `b = 12` is `"1100"`, so `s2 = 2`. 
 Since `s1 == s2`, the score of `a` and `b` is `s1 * s2 = 2 * 2 = 4`.

## Key Insight
Store previously seen elements or their frequencies in a hash map to achieve instant $O(1)$ lookup rather than nested $O(n^2)$ iterations.

## Approach
To solve **Binary Digit Score**, we observe the problem requirements and utilize the **Bit Manipulation** technique. We employ bitwise operations (`&`, `|`, `^`, `~`, `<<`, `>>`) to directly manipulate bits in constant time without allocating dynamic auxiliary structures.

## Algorithm
1. Apply bitwise masks or shift operators.
2. Accumulate bitwise state to determine final output.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `a = 14, b = 6`.
2. **Processing Steps:** We apply **Complement Lookup / Hash Table Frequency** using our **Dictionary / Hash Map**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `6`.
4. **Verification:** The binary representation of `a = 14` is `"1110"`, so `s1 = 3`. 
 The binary representation of `b = 6` is `"110"`, so `s2 = 2`. 
 Since `s1 > s2`, the score of `a` and `b` is `s1 * s2 = 3 * 2 = 6`.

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
    def calculateScore(self, a: int, b: int) -> int:
        s1 = a.bit_count()
        s2 = b.bit_count()
        return s1 * s2 if s1 >= s2 else s2 // s1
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
- [3945. Digit Frequency Score](../../3501-4000/3945-digit-frequency-score/)
- [2155. All Divisions With the Highest Score of a Binary Array](../../2001-2500/2155-all-divisions-with-the-highest-score-of-a-binary-array/)
- [3781. Maximum Score After Binary Swaps](../../3501-4000/3781-maximum-score-after-binary-swaps/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/binary-digit-score/)
