# LeetCode 4081: Prime Subset Selection II

**LeetCode Problem #4081 — Prime Subset Selection II**
Solve LeetCode Prime Subset Selection II using JavaScript and Dynamic Programming. This solution finds the optimal result using Memoization & State Transition in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Prime Subset Selection II |
| LeetCode | #4081 |
| Difficulty | Hard |
| Language | JavaScript |
| Algorithm | Memoization & State Transition |
| Data Structure | DP Table / Array |
| Pattern | Dynamic Programming |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given two integers `n` and `s`.

Consider all ** prime ** numbers less than or equal to `n`. Select a ** subset ** of these primes such that:

Each prime can be selected **at most once**. 
 The **sum** of the selected primes is as **large** as possible while remaining **less than or equal** to `s`. 
 Among subsets with the **maximum** sum, select one containing the **fewest** primes. 
 If multiple subsets remain tied, select the one whose elements, written in increasing order, form the ** lexicographically smallest ** array.

Return an integer array containing the selected primes in **increasing** order. If no valid **non-empty** subset exists, return an empty array.

## Constraints
- `1 <= n <= 1000`
- `1 <= s <= 1000`

## Examples
### Example 1
- **Input:** `n = 7, s = 20`
- **Output:** `[2, 3, 5, 7]`
- **Explanation:** The prime numbers less than or equal to `n = 7` are 2, 3, 5, and 7. 
 The sum of all these primes is `2 + 3 + 5 + 7 = 17`, which is less than or equal to `s = 20`. 
 Thus, the answer is `[2, 3, 5, 7]`.

### Example 2
- **Input:** `n = 15, s = 18`
- **Output:** `[5,13]`
- **Explanation:** The prime numbers less than or equal to 15 are 2, 3, 5, 7, 11, and 13. 
 The subsets with sum 18 are `[5, 13]`, `[7, 11]`, `[2, 3, 13]`, and `[2, 5, 11]`. Since this sum equals `s`, it is the maximum possible sum. 
 Among these subsets, `[5, 13]` and `[7, 11]` contain the fewest primes: two. 
 Between these two subsets, `[5, 13]` is lexicographically smaller because its first element, 5, is smaller than 7. Thus, the answer is `[5, 13]`.

### Example 3
- **Input:** `n = 5, s = 1`
- **Output:** `[]`
- **Explanation:** The smallest prime number is 2, which is greater than `s = 1`. 
 Thus, no prime can be selected, so the answer is an empty array.

## Key Insight
Break down the main problem into overlapping subproblems, storing optimal intermediate states in a DP table or memoization array to avoid re-computation.

## Approach
To solve **Prime Subset Selection II**, we observe the problem requirements and utilize the **Array / General** technique. We decompose the problem into overlapping subproblems using a **Array**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 7, s = 20`.
2. **Processing Steps:** We apply **Memoization & State Transition** using our **DP Table / Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `[2, 3, 5, 7]`.
4. **Verification:** The prime numbers less than or equal to `n = 7` are 2, 3, 5, and 7. 
 The sum of all these primes is `2 + 3 + 5 + 7 = 17`, which is less than or equal to `s = 20`. 
 Thus, the answer is `[2, 3, 5, 7]`.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(n) — Memory footprint corresponds to auxiliary storage for DP Table / Array.

## Pattern
**Dynamic Programming**

## Topics
- Dynamic Programming
- Memoization
- State Transition

## Language
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var maxPrimeSubset = function(n, s) {
    const limit = Math.min(n, s);
    if (limit < 2) return [];

    const isPrime = new Uint8Array(limit + 1);
    isPrime.fill(1, 2);
    for (let i = 2; i * i <= limit; i++) {
        if (isPrime[i]) {
            for (let j = i * i; j <= limit; j += i) {
                isPrime[j] = 0;
            }
        }
    }

    const primes = [];
    for (let p = 2; p <= limit; p++) {
        if (isPrime[p]) primes.push(p);
    }

    const k = primes.length;
    const INF = 10000;

    const stride = s + 1;
    const dp = new Int16Array((k + 1) * stride);
    dp.fill(INF);
    dp[k * stride + 0] = 0;

    for (let i = k - 1; i >= 0; i--) {
        const p = primes[i];
        const curRow = i * stride;
        const nextRow = (i + 1) * stride;

        for (let rem = 0; rem <= s; rem++) {
            let best = dp[nextRow + rem];
            if (rem >= p && dp[nextRow + (rem - p)] + 1 < best) {
                best = dp[nextRow + (rem - p)] + 1;
            }
            dp[curRow + rem] = best;
        }
    }

    let bestSum = 0;
    for (let sum = s; sum >= 2; sum--) {
        if (dp[sum] < INF) {
            bestSum = sum;
            break;
        }
    }

    if (bestSum === 0) return [];

    const result = [];
    let rem = bestSum;
    for (let i = 0; i < k && rem > 0; i++) {
        const p = primes[i];
        const curRow = i * stride;
        const nextRow = (i + 1) * stride;
        if (rem >= p && dp[nextRow + (rem - p)] + 1 === dp[curRow + rem]) {
            result.push(p);
            rem -= p;
        }
    }

    return result;
};
```

## Why This Works
By utilizing **Dynamic Programming**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Incorrect base case initialization.
2. Flawed state transition equation.
3. Storing unnecessary state leading to Memory Limit Exceeded (MLE).

## Interview Notes
- **Tests:** Subproblem decomposition, state transition logic, and space optimization.
- **Follow-up:** Can space complexity be reduced from $O(n^2)$ to $O(n)$ or $O(1)$?

## Related Problems
- [4079. Prime Subset Selection I](../../4001-4500/4079-prime-subset-selection-i/)
- [4086. Minimum Interval Selection to Cover Target Intervals](../../4001-4500/4086-minimum-interval-selection-to-cover-target-intervals/)
- [762. Prime Number of Set Bits in Binary Representation](../../0501-1000/0762-prime-number-of-set-bits-in-binary-representation/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/prime-subset-selection-ii/)
