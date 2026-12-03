# LeetCode 3941: Password Strength

**LeetCode Problem #3941 — Password Strength**
Solve LeetCode Password Strength using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Password Strength |
| LeetCode | #3941 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a string `password`.

The **strength** of the password is calculated based on the following rules:

1 point for each distinct lowercase letter (`'a'` to `'z'`). 
 2 points for each distinct uppercase letter (`'A'` to `'Z'`). 
 3 points for each distinct digit (`'0'` to `'9'`). 
 5 points for each distinct special character from the set `"!@#$"`.

Each character contributes **at most** once, even if it appears multiple times.

Return an integer denoting the strength of the password.

## Constraints
- `1 <= password.length <= 10^5`
- `password` consists of lowercase and uppercase English letters, digits, and special characters from `"!@#$"`.

## Examples
### Example 1
- **Input:** `password = "aA1!"`
- **Output:** `11`
- **Explanation:** The distinct characters are `'a'`, `'A'`, `'1'` and `'!'`. 
 Thus, the `strength = 1 + 2 + 3 + 5 = 11`.

### Example 2
- **Input:** `password = "bbB11#"`
- **Output:** `11`
- **Explanation:** The distinct characters are `'b'`, `'B'`, `'1'` and `'#'`. 
 Thus, the `strength = 1 + 2 + 3 + 5 = 11`.​​​​​​​

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Password Strength**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `password = "aA1!"`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `11`.
4. **Verification:** The distinct characters are `'a'`, `'A'`, `'1'` and `'!'`. 
 Thus, the `strength = 1 + 2 + 3 + 5 = 11`.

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
    def passwordStrength(self, password: str) -> int:
        total = 0
        for ch in set(password):
            if ch.islower():
                total += 1
            elif ch.isupper():
                total += 2
            elif ch.isdigit():
                total += 3
            elif ch in "!@#$":
                total += 5
        return total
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
- [2281. Sum of Total Strength of Wizards](../../2001-2500/2281-sum-of-total-strength-of-wizards/)
- [2708. Maximum Strength of a Group](../../2501-3000/2708-maximum-strength-of-a-group/)
- [3077. Maximum Strength of K Disjoint Subarrays](../../3001-3500/3077-maximum-strength-of-k-disjoint-subarrays/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/password-strength/)
