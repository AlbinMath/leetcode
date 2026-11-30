# LeetCode 2299: Strong Password Checker II

**LeetCode Problem #2299 — Strong Password Checker II**
Solve LeetCode Strong Password Checker II using Python and Two Pointers. This solution finds the optimal result using Two Pointer Convergence & Scanning in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Strong Password Checker II |
| LeetCode | #2299 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | Two Pointer Convergence & Scanning |
| Data Structure | Array |
| Pattern | Two Pointers |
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
Use two pointers moving toward each other or in parallel to process elements in a single pass without quadratic nested loops.

## Approach
To solve **Strong Password Checker II**, we observe the problem requirements and utilize the **Array / General** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `password = "IloveLe3tcode!"`.
2. **Processing Steps:** We apply **Two Pointer Convergence & Scanning** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `true`.
4. **Verification:** The password meets all the requirements. Therefore, we return true.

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
By utilizing **Two Pointers**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Failing to sort the array when ordering is required.
2. Not skipping duplicate elements leading to non-unique pairs.
3. Pointer out-of-bounds errors on edge inputs.

## Interview Notes
- **Tests:** In-place array traversal, duplicate elimination, and pointer convergence.
- **Follow-up:** Can this approach be extended to 3Sum or 4Sum variants?

## Related Problems
- [420. Strong Password Checker](../../0001-0500/0420-strong-password-checker/)
- [2932. Maximum Strong Pair XOR I](../../2501-3000/2932-maximum-strong-pair-xor-i/)
- [2935. Maximum Strong Pair XOR II](../../2501-3000/2935-maximum-strong-pair-xor-ii/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/strong-password-checker-ii/)
