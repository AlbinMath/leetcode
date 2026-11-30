# LeetCode 4070: Minimum Rotations to Dial a Number I

**LeetCode Problem #4070 — Minimum Rotations to Dial a Number I**
Solve LeetCode Minimum Rotations to Dial a Number I using JavaScript and Math & Logic. This solution finds the optimal result using Mathematical Simulation & Modular Arithmetic in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Rotations to Dial a Number I |
| LeetCode | #4070 |
| Difficulty | Easy |
| Language | JavaScript |
| Algorithm | Mathematical Simulation & Modular Arithmetic |
| Data Structure | Primitive Types |
| Pattern | Math & Logic |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a string `s` of length 10 consisting of digits.

The dial contains the digits 0 through 9 in order and is **circular**, so 0 and 9 are adjacent. The pointer initially points to 0.

To dial each digit of `s` **in order**, rotate the pointer until it points to that digit. Each rotation moves the pointer to an **adjacent** digit, and you may rotate in **either** direction. Dialing a digit that the pointer already points to requires no rotations.

Return the **minimum** total number of rotations needed to dial every digit of `s`.

## Constraints
- `s.length == 10`
- `s` consists only of digits `'0'` to `'9'`

## Examples
### Example 1
- **Input:** `s = "0192837465"`
- **Output:** `25`
- **Explanation:** Step 
 From 
 To 
 Rotations 
 
 
 
 
 1 
 0 
 0 
 0 
 
 
 2 
 0 
 1 
 1 
 
 
 3 
 1 
 9 
 2 
 
 
 4 
 9 
 2 
 3 
 
 
 5 
 2 
 8 
 4 
 
 
 6 
 8 
 3 
 5 
 
 
 7 
 3 
 7 
 4 
 
 
 8 
 7 
 4 
 3 
 
 
 9 
 4 
 6 
 2 
 
 
 10 
 6 
 5 
 1 
 
 
 

 The total is `0 + 1 + 2 + 3 + 4 + 5 + 4 + 3 + 2 + 1 = 25`, which is the minimum total number of rotations.

### Example 2
- **Input:** `s = "1200210200"`
- **Output:** `12`
- **Explanation:** Step 
 From 
 To 
 Rotations 
 
 
 
 
 1 
 0 
 1 
 1 
 
 
 2 
 1 
 2 
 1 
 
 
 3 
 2 
 0 
 2 
 
 
 4 
 0 
 0 
 0 
 
 
 5 
 0 
 2 
 2 
 
 
 6 
 2 
 1 
 1 
 
 
 7 
 1 
 0 
 1 
 
 
 8 
 0 
 2 
 2 
 
 
 9 
 2 
 0 
 2 
 
 
 10 
 0 
 0 
 0 
 
 
 

 The total is `1 + 1 + 2 + 0 + 2 + 1 + 1 + 2 + 2 + 0 = 12`, which is the minimum total number of rotations.

## Key Insight
Leverage **Math & Logic** with **Primitive Types** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Minimum Rotations to Dial a Number I**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s = "0192837465"`.
2. **Processing Steps:** We apply **Mathematical Simulation & Modular Arithmetic** using our **Primitive Types**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `25`.
4. **Verification:** Step 
 From 
 To 
 Rotations 
 
 
 
 
 1 
 0 
 0 
 0 
 
 
 2 
 0 
 1 
 1 
 
 
 3 
 1 
 9 
 2 
 
 
 4 
 9 
 2 
 3 
 
 
 5 
 2 
 8 
 4 
 
 
 6 
 8 
 3 
 5 
 
 
 7 
 3 
 7 
 4 
 
 
 8 
 7 
 4 
 3 
 
 
 9 
 4 
 6 
 2 
 
 
 10 
 6 
 5 
 1 
 
 
 

 The total is `0 + 1 + 2 + 3 + 4 + 5 + 4 + 3 + 2 + 1 = 25`, which is the minimum total number of rotations.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Primitive Types.

## Pattern
**Math & Logic**

## Topics
- Math
- Simulation

## Language
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var minRotations = function(s) {
    let current = 0;
    let rotations = 0;

    for (const char of s) {
        const next = Number(char);
        const diff = Math.abs(next - current);

        rotations += Math.min(diff, 10 - diff);

        current = next;
    }

    return rotations;
};
```

## Why This Works
By utilizing **Math & Logic**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [4071. Minimum Rotations to Dial a Number II](../../4001-4500/4071-minimum-rotations-to-dial-a-number-ii/)
- [1007. Minimum Domino Rotations For Equal Row](../../1001-1500/1007-minimum-domino-rotations-for-equal-row/)
- [1210. Minimum Moves to Reach Target with Rotations](../../1001-1500/1210-minimum-moves-to-reach-target-with-rotations/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-rotations-to-dial-a-number-i/)
