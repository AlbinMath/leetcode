# LeetCode 3803: Count Residue Prefixes

**LeetCode Problem #3803 — Count Residue Prefixes**
Solve LeetCode Count Residue Prefixes using Python and Prefix Sum. This solution finds the optimal result using Prefix Sum Precomputation in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count Residue Prefixes |
| LeetCode | #3803 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | Prefix Sum Precomputation |
| Data Structure | Prefix Array |
| Pattern | Prefix Sum |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given a string `s` consisting only of lowercase English letters.

A **prefix** of `s` is called a **residue** if the number of **distinct characters** in the **prefix** is equal to `len(prefix) % 3`.

Return the count of **residue** prefixes in `s`.

A **prefix** of a string is a **non-empty substring** that starts from the beginning of the string and extends to any point within it.

## Constraints
- `1 <= s.length <= 100`
- `s` contains only lowercase English letters.

## Examples
### Example 1
- **Input:** `s = "abc"`
- **Output:** `2`
- **Explanation:** ​​​​​​​ 

 
 Prefix `"a"` has 1 distinct character and length modulo 3 is 1, so it is a residue. 
 Prefix `"ab"` has 2 distinct characters and length modulo 3 is 2, so it is a residue. 
 Prefix `"abc"` does not satisfy the condition. Thus, the answer is 2.

### Example 2
- **Input:** `s = "dd"`
- **Output:** `1`
- **Explanation:** Prefix `"d"` has 1 distinct character and length modulo 3 is 1, so it is a residue. 
 Prefix `"dd"` has 1 distinct character but length modulo 3 is 2, so it is not a residue. Thus, the answer is 1.

### Example 3
- **Input:** `s = "bob"`
- **Output:** `2`
- **Explanation:** Prefix `"b"` has 1 distinct character and length modulo 3 is 1, so it is a residue. 
 Prefix `"bo"` has 2 distinct characters and length mod 3 is 2, so it is a residue. Thus, the answer is 2.

## Key Insight
Leverage **Prefix Sum** with **Prefix Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Count Residue Prefixes**, we observe the problem requirements and utilize the **Prefix Sum** technique. We iterate through the inputs using **Prefix Sum Precomputation**, leveraging a **Prefix Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Prefix Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s = "abc"`.
2. **Processing Steps:** We apply **Prefix Sum Precomputation** using our **Prefix Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `2`.
4. **Verification:** ​​​​​​​ 

 
 Prefix `"a"` has 1 distinct character and length modulo 3 is 1, so it is a residue. 
 Prefix `"ab"` has 2 distinct characters and length modulo 3 is 2, so it is a residue. 
 Prefix `"abc"` does not satisfy the condition. Thus, the answer is 2.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(n) — Memory footprint corresponds to auxiliary storage for Prefix Array.

## Pattern
**Prefix Sum**

## Topics
- Prefix Sum
- Array

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
class Solution:
    def residuePrefixes(self, s: str) -> int:
        seen = set()
        ans = 0
        for i, ch in enumerate(s):
            seen.add(ch)
            if len(seen) == (i + 1) % 3:
                ans += 1
        return ans
```

## Why This Works
By utilizing **Prefix Sum**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [2255. Count Prefixes of a Given String](../../2001-2500/2255-count-prefixes-of-a-given-string/)
- [4006. Count Valid Prefixes](../../4001-4500/4006-count-valid-prefixes/)
- [2640. Find the Score of All Prefixes of an Array](../../2501-3000/2640-find-the-score-of-all-prefixes-of-an-array/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-residue-prefixes/)
