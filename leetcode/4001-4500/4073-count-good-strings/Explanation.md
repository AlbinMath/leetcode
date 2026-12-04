# LeetCode 4073: Count Good Strings

**LeetCode Problem #4073 — Count Good Strings**
Solve LeetCode Count Good Strings using JavaScript and Tree & Graph. This solution finds the optimal result using Depth-First Search (DFS) / Breadth-First Search (BFS) in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count Good Strings |
| LeetCode | #4073 |
| Difficulty | Hard |
| Language | JavaScript |
| Algorithm | Depth-First Search (DFS) / Breadth-First Search (BFS) |
| Data Structure | Tree / Graph / Grid |
| Pattern | Tree & Graph |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an integer `n`.

A string is considered **good** if it consists only of the characters `'a'` and `'b'`, and one of the following holds:

It contains exactly one **distinct** character, and its length is **odd**. 
 It can be written as `s = s1 + s2`, where `s1` and `s2` are **non-empty good** strings, and the last character of `s1` is different from the first character of `s2`.

Return the number of **good** strings of length `n`, modulo `10^9 + 7`.

Here, `+` denotes string concatenation.

## Constraints
- `1 <= n <= 10^15`

## Examples
### Example 1
- **Input:** `n = 4`
- **Output:** `6`
- **Explanation:** The good strings are `"aaab"`, `"abbb"`, `"baaa"`, `"bbba"`, `"abab"`, and `"baba"`. 
 For example, `"aaab" = "aaa" + "b"`. Both parts are good because each contains one distinct character and has odd length, and their characters at the boundary are different. 
 Also, `"ab" = "a" + "b"` is good, so `"abab" = "ab" + "ab"` is good because the boundary characters are different. 
 Thus, the answer is 6.

### Example 2
- **Input:** `n = 3`
- **Output:** `4`
- **Explanation:** The good strings are `"aaa"`, `"bbb"`, `"aba"`, and `"bab"`. Thus, the answer is 4.

### Example 3
- **Input:** `n = 2`
- **Output:** `2`
- **Explanation:** The good strings are `"ab"` and `"ba"`. Thus, the answer is 2.

## Key Insight
Leverage **Tree & Graph** with **Tree / Graph / Grid** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Count Good Strings**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 4`.
2. **Processing Steps:** We apply **Depth-First Search (DFS) / Breadth-First Search (BFS)** using our **Tree / Graph / Grid**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `6`.
4. **Verification:** The good strings are `"aaab"`, `"abbb"`, `"baaa"`, `"bbba"`, `"abab"`, and `"baba"`. 
 For example, `"aaab" = "aaa" + "b"`. Both parts are good because each contains one distinct character and has odd length, and their characters at the boundary are different. 
 Also, `"ab" = "a" + "b"` is good, so `"abab" = "ab" + "ab"` is good because the boundary characters are different. 
 Thus, the answer is 6.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(n) — Memory footprint corresponds to auxiliary storage for Tree / Graph / Grid.

## Pattern
**Tree & Graph**

## Topics
- Tree
- Graph
- DFS
- BFS

## Language
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var countGoodStrings = function(n) {
    const MOD = 1000000007n;

    function fib(n) {
        if (n === 0n) {
            return [0n, 1n];
        }

        const [a, b] = fib(n / 2n);

        const c = (a * ((2n * b - a + MOD) % MOD)) % MOD;
        const d = (a * a + b * b) % MOD;

        if (n % 2n === 0n) {
            return [c, d];
        }

        return [d, (c + d) % MOD];
    }

    const [fn] = fib(BigInt(n));

    return Number((2n * fn) % MOD);
};
```

## Why This Works
By utilizing **Tree & Graph**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [2466. Count Ways To Build Good Strings](../../2001-2500/2466-count-ways-to-build-good-strings/)
- [1397. Find All Good Strings](../../1001-1500/1397-find-all-good-strings/)
- [1448. Count Good Nodes in Binary Tree](../../1001-1500/1448-count-good-nodes-in-binary-tree/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-good-strings/)
