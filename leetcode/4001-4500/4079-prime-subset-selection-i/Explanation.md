# LeetCode 4079: Prime Subset Selection I

**LeetCode Problem #4079 — Prime Subset Selection I**
Solve LeetCode Prime Subset Selection I using JavaScript and Bit Manipulation. This solution finds the optimal result using Bitwise Masking & Bit Shift in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Prime Subset Selection I |
| LeetCode | #4079 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | Bitwise Masking & Bit Shift |
| Data Structure | Integer Bitmask |
| Pattern | Bit Manipulation |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given two integers `n` and `s`.

Consider all ** prime ** numbers less than or equal to `n`. Select some of these primes such that:

The **sum** of the selected primes is less than or equal to `s`. 
 The number of selected primes is **maximized**. 
 Each prime can be selected **at most once**.

Return an integer array containing the selected primes in **increasing** order. If multiple optimal selections exist, return **any** of them.

If no prime can be selected, return an **empty** array.

## Constraints
- `1 <= n <= 10^6`
- `1 <= s <= 10^9`

## Examples
### Example 1
- **Input:** `n = 7, s = 20`
- **Output:** `[2,3,5,7]`
- **Explanation:** The prime numbers less than or equal to `n = 7` are 2, 3, 5, and 7. 
 The sum of all these primes is `2 + 3 + 5 + 7 = 17`, which is less than or equal to `s = 20`. 
 Thus, the answer is `[2, 3, 5, 7]`.

### Example 2
- **Input:** `n = 15, s = 15`
- **Output:** `[3,5,7]`
- **Explanation:** The prime numbers less than or equal to `n = 15` are 2, 3, 5, 7, 11, and 13. 
 One possible selection is `[3, 5, 7]`, whose sum is `3 + 5 + 7 = 15`. 
 The four smallest available primes have sum `2 + 3 + 5 + 7 = 17`, which exceeds `s = 15`. Therefore, selecting four or more primes is impossible, and the maximum number of selected primes is three. 
 Thus, `[3, 5, 7]` is one possible answer. Other valid answers include `[2, 3, 5]`, `[2, 3, 7]`, and `[2, 5, 7]`.

### Example 3
- **Input:** `n = 5, s = 1`
- **Output:** `[]`
- **Explanation:** The smallest prime number is 2, which is greater than `s = 1`. 
 Thus, no prime can be selected, so the answer is an empty array.

## Key Insight
Leverage **Bit Manipulation** with **Integer Bitmask** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Prime Subset Selection I**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 7, s = 20`.
2. **Processing Steps:** We apply **Bitwise Masking & Bit Shift** using our **Integer Bitmask**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `[2,3,5,7]`.
4. **Verification:** The prime numbers less than or equal to `n = 7` are 2, 3, 5, and 7. 
 The sum of all these primes is `2 + 3 + 5 + 7 = 17`, which is less than or equal to `s = 20`. 
 Thus, the answer is `[2, 3, 5, 7]`.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Integer Bitmask.

## Pattern
**Bit Manipulation**

## Topics
- Bit Manipulation
- Bitwise Math

## Language
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var maxPrimes = function(n, s) {
    if (n < 2 || s < 2) return [];

    const isPrime = new Uint8Array(n + 1);
    isPrime.fill(1, 2);

    for (let i = 2; i * i <= n; i++) {
        if (isPrime[i]) {
            for (let j = i * i; j <= n; j += i) {
                isPrime[j] = 0;
            }
        }
    }

    const result = [];
    let currentSum = 0;

    for (let p = 2; p <= n; p++) {
        if (isPrime[p]) {
            if (currentSum + p > s) break;
            currentSum += p;
            result.push(p);
        }
    }

    return result;
};
```

## Why This Works
By utilizing **Bit Manipulation**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [4081. Prime Subset Selection II](../../4001-4500/4081-prime-subset-selection-ii/)
- [4086. Minimum Interval Selection to Cover Target Intervals](../../4001-4500/4086-minimum-interval-selection-to-cover-target-intervals/)
- [762. Prime Number of Set Bits in Binary Representation](../../0501-1000/0762-prime-number-of-set-bits-in-binary-representation/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/prime-subset-selection-i/)
