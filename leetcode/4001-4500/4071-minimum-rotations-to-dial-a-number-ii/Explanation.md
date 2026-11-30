# LeetCode 4071: Minimum Rotations to Dial a Number II

**LeetCode Problem #4071 — Minimum Rotations to Dial a Number II**
Solve LeetCode Minimum Rotations to Dial a Number II using JavaScript and Math & Logic. This solution finds the optimal result using Mathematical Simulation & Modular Arithmetic in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Rotations to Dial a Number II |
| LeetCode | #4071 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | Mathematical Simulation & Modular Arithmetic |
| Data Structure | Primitive Types |
| Pattern | Math & Logic |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer `n` and a string `s` of length `n` consisting of digits.

The dial contains the digits 0 through 9 in order and is **circular**, so 0 and 9 are adjacent. The pointer initially points to 0.

To dial each digit of `s` **in order**, rotate the pointer until it points to that digit. Each rotation moves the pointer to an **adjacent** digit, and you may rotate in **either** direction. Dialing a digit that the pointer already points to requires no rotations.

Before dialing, you may perform the following operation **at most once**:

Choose an index `k` such that `0 <= k < n` and **reverse** the ** suffix ** `s[k..n - 1]`.

Return the **minimum** total number of rotations needed to dial the string after optimally choosing whether to perform the operation and which suffix to reverse.

## Constraints
- `1 <= n == s.length <= 10^5`​​​​​​​
- `s` consists only of digits `'0'` to `'9'`

## Examples
### Example 1
- **Input:** `n = 4, s = "1502"`
- **Output:** `9`
- **Explanation:** Reverse the suffix starting at `k = 1` to obtain `"1205"`, then dial it. 

 
 
 
 Step 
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
 5 
 5 
 
 
 

 The total is `1 + 1 + 2 + 5 = 9`, which is the minimum total number of rotations.

### Example 2
- **Input:** `n = 4, s = "2916"`
- **Output:** `12`
- **Explanation:** Choose not to reverse a suffix and dial `"2916"`. 

 
 
 
 Step 
 From 
 To 
 Rotations 
 
 
 
 
 1 
 0 
 2 
 2 
 
 
 2 
 2 
 9 
 3 
 
 
 3 
 9 
 1 
 2 
 
 
 4 
 1 
 6 
 5 
 
 
 

 The total is `2 + 3 + 2 + 5 = 12`, which is the minimum total number of rotations.

### Example 3
- **Input:** `n = 4, s = "4219"`
- **Output:** `6`
- **Explanation:** Reverse the suffix starting at `k = 0`, which reverses the entire string, to obtain `"9124"`, then dial it. 

 
 
 
 Step 
 From 
 To 
 Rotations 
 
 
 
 
 1 
 0 
 9 
 1 
 
 
 2 
 9 
 1 
 2 
 
 
 3 
 1 
 2 
 1 
 
 
 4 
 2 
 4 
 2 
 
 
 

 The total is `1 + 2 + 1 + 2 = 6`, which is the minimum total number of rotations.

## Key Insight
Leverage **Math & Logic** with **Primitive Types** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Minimum Rotations to Dial a Number II**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 4, s = "1502"`.
2. **Processing Steps:** We apply **Mathematical Simulation & Modular Arithmetic** using our **Primitive Types**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `9`.
4. **Verification:** Reverse the suffix starting at `k = 1` to obtain `"1205"`, then dial it. 

 
 
 
 Step 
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
 5 
 5 
 
 
 

 The total is `1 + 1 + 2 + 5 = 9`, which is the minimum total number of rotations.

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
var minRotations = function(n, s) {
    const dist = (a, b) => {
        const diff = Math.abs(a - b);
        return Math.min(diff, 10 - diff);
    };

    const prefix = new Array(n + 1).fill(0);

    for (let i = 0; i < n; i++) {
        const digit = Number(s[i]);

        if (i === 0) {
            prefix[i + 1] = dist(0, digit);
        } else {
            prefix[i + 1] =
                prefix[i] + dist(Number(s[i - 1]), digit);
        }
    }

    const suffix = new Array(n + 1).fill(0);

    for (let i = n - 2; i >= 0; i--) {
        suffix[i] =
            suffix[i + 1] +
            dist(Number(s[i]), Number(s[i + 1]));
    }

    let answer = prefix[n];

    for (let k = 0; k < n; k++) {
        const previous = k === 0 ? 0 : Number(s[k - 1]);
        const last = Number(s[n - 1]);

        const cost =
            prefix[k] +
            dist(previous, last) +
            suffix[k];

        answer = Math.min(answer, cost);
    }

    return answer;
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
- [4070. Minimum Rotations to Dial a Number I](../../4001-4500/4070-minimum-rotations-to-dial-a-number-i/)
- [1007. Minimum Domino Rotations For Equal Row](../../1001-1500/1007-minimum-domino-rotations-for-equal-row/)
- [1210. Minimum Moves to Reach Target with Rotations](../../1001-1500/1210-minimum-moves-to-reach-target-with-rotations/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-rotations-to-dial-a-number-ii/)
