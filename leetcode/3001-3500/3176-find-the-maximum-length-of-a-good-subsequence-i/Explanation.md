# LeetCode 3176: Find the Maximum Length of a Good Subsequence I

**LeetCode Problem #3176 — Find the Maximum Length of a Good Subsequence I**
Solve LeetCode Find the Maximum Length of a Good Subsequence I using JavaScript and Dynamic Programming. This solution finds the optimal result using Memoization & State Transition in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Find the Maximum Length of a Good Subsequence I |
| LeetCode | #3176 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | Memoization & State Transition |
| Data Structure | DP Table / Array |
| Pattern | Dynamic Programming |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an integer array `nums` and a **non-negative** integer `k`. A sequence of integers `seq` is called **good** if there are **at most** `k` indices `i` in the range `[0, seq.length - 2]` such that `seq[i] != seq[i + 1]`.

Return the **maximum** possible length of a **good** subsequence of `nums`.

## Constraints
- `1 <= nums.length <= 500`
- `1 <= nums[i] <= 10^9`
- `0 <= k <= min(nums.length, 25)`

## Examples
### Example 1
- **Input:** `nums = [1,2,1,1,3], k = 2`
- **Output:** `4`
- **Explanation:** The maximum length subsequence is `[ 1 , 2 , 1 , 1 ,3]`.

### Example 2
- **Input:** `nums = [1,2,3,4,5,1], k = 0`
- **Output:** `2`
- **Explanation:** The maximum length subsequence is `[ 1 ,2,3,4,5, 1 ]`.

## Key Insight
Break down the main problem into overlapping subproblems, storing optimal intermediate states in a DP table or memoization array to avoid re-computation.

## Approach
To solve **Find the Maximum Length of a Good Subsequence I**, we observe the problem requirements and utilize the **Dynamic Programming** technique. By maintaining a **DP Table / Array**, we can store elements and their corresponding indices or frequencies. This allows us to look up complements or past values in $O(1)$ time instead of scanning through nested iterations.

## Algorithm
1. Initialize a **DP Table / Array** to record observed values and indices.
2. Iterate through elements, querying the hash map for complementary conditions.
3. Insert the current element into the hash map if no match is found.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,2,1,1,3], k = 2`.
2. **Processing Steps:** We apply **Memoization & State Transition** using our **DP Table / Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `4`.
4. **Verification:** The maximum length subsequence is `[ 1 , 2 , 1 , 1 ,3]`.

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
var maximumLength = function(nums, k) {
    const dp = new Map();

    const best = new Array(k + 1).fill(0);

    for (const num of nums) {

        if (!dp.has(num)) {
            dp.set(num, new Array(k + 1).fill(0));
        }

        const current = dp.get(num);

        for (let j = k; j >= 0; j--) {

            let same = current[j] + 1;
            let different = 0;

            if (j > 0) {
                different = best[j - 1] + 1;
            }

            current[j] = Math.max(same, different);
            best[j] = Math.max(best[j], current[j]);
        }
    }

    return best[k];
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
- [3177. Find the Maximum Length of a Good Subsequence II](../../3001-3500/3177-find-the-maximum-length-of-a-good-subsequence-ii/)
- [3201. Find the Maximum Length of Valid Subsequence I](../../3001-3500/3201-find-the-maximum-length-of-valid-subsequence-i/)
- [3202. Find the Maximum Length of Valid Subsequence II](../../3001-3500/3202-find-the-maximum-length-of-valid-subsequence-ii/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/find-the-maximum-length-of-a-good-subsequence-i/)
