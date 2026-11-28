# LeetCode 2299: Strong Password Checker II

**LeetCode Problem #2299 — Strong Password Checker II**
Solve LeetCode Strong Password Checker II using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Strong Password Checker II |
| LeetCode | #2299 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
A password is said to be **strong** if it satisfies all the following criteria:

It has at least `8` characters. 
 It contains at least **one lowercase** letter. 
 It contains at least **one uppercase** letter. 
 It contains at least **one digit**. 
 It contains at least **one special character**. The special characters are the characters in the following string: `"!@#$%^&*()-+"`. 
 It does **not** contain `2` of the same character in adjacent positions (i.e., `"aab"` violates this condition, but `"aba"` does not).

Given a string `password`, return `true`* if it is a **strong** password*. Otherwise, return `false`.

## Constraints
- `1 <= password.length <= 100`
- `password` consists of letters, digits, and special characters: `"!@#$%^&*()-+"`.

## Examples
### Example 1
- **Input:** `password = "IloveLe3tcode!"`
- **Output:** `true`
- **Explanation:** The password meets all the requirements. Therefore, we return true.

### Example 2
- **Input:** `password = "Me+You--IsMyDream"`
- **Output:** `false`
- **Explanation:** The password does not contain a digit and also contains 2 of the same character in adjacent positions. Therefore, we return false.

### Example 3
- **Input:** `password = "1aB!"`
- **Output:** `false`
- **Explanation:** The password does not meet the length requirement. Therefore, we return false.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Strong Password Checker II**, we observe the problem requirements and utilize the **Array / General** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `password = "IloveLe3tcode!"`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `true`.
4. **Verification:** The password meets all the requirements. Therefore, we return true.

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
    def strongPasswordCheckerII(self, password: str) -> bool:
        if len(password) < 8:
            return False

        special = set("!@#$%^&*()-+")
        has_lower = has_upper = has_digit = has_special = False

        for i, ch in enumerate(password):
            if i > 0 and ch == password[i - 1]:
                return False
            if ch.islower():
                has_lower = True
            elif ch.isupper():
                has_upper = True
            elif ch.isdigit():
                has_digit = True
            elif ch in special:
                has_special = True

        return has_lower and has_upper and has_digit and has_special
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
- [420. Strong Password Checker](../../0001-0500/0420-strong-password-checker/)
- [1051. Height Checker](../../1001-1500/1051-height-checker/)
- [2932. Maximum Strong Pair XOR I](../../2501-3000/2932-maximum-strong-pair-xor-i/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/strong-password-checker-ii/)
