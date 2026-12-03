# LeetCode 3995: Minimum Cost to Convert String III

**LeetCode Problem #3995 — Minimum Cost to Convert String III**
Solve LeetCode Minimum Cost to Convert String III using JavaScript and Dynamic Programming. This solution finds the optimal result using Memoization & State Transition in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Cost to Convert String III |
| LeetCode | #3995 |
| Difficulty | Hard |
| Language | JavaScript |
| Algorithm | Memoization & State Transition |
| Data Structure | DP Table / Array |
| Pattern | Dynamic Programming |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given two strings, `source` and `target`.

You are also given a 2D string array `rules`, where `rules[i] = [pattern_i, replacement_i]`, and an integer array `costs`, where `costs[i]` is the base cost of applying `rules[i]`. Both arrays have the same length. Additionally, `pattern_i` and `replacement_i` have the same length.

You may apply **any** rule **any** number of times. Each rule application works as follows:

Choose an index `l` such that the range of positions from `l` to `l + pattern_i.length - 1` exists in the current string and **none** of these positions has been used in a previous rule application. 
 For each index `j`, the character `pattern_i[j]` must either be **equal** to the current character at position `l + j`, or be `'*'`. 
 Replace the characters in this range with `replacement_i`. The replacement is used **exactly** as given and does not contain wildcards. 
 The cost of this rule application is `costs[i]` **plus** the number of `'*'` characters in `pattern_i`. 
 Once a character position has been used in a rule application, it **cannot** be used in any **later** rule application.

Since every `pattern_i` and `replacement_i` have the same length, character positions are preserved after every rule application.

Return the **minimum** total cost required to transform `source` into `target`. If it is impossible, return -1.

## Constraints
- `1 <= source.length == target.length <= 5000`
- `source` and `target` consist of lowercase English letters.
- `1 <= rules.length == costs.length <= 200`
- `rules[i] = [pattern_i, replacement_i]`
- `1 <= pattern_i.length == replacement_i.length <= 20`
- `pattern_i` contains at least one lowercase English letter and at most 5 `'*'` characters.
- `replacement_i` contains only lowercase English letters.
- `1 <= costs[i] <= 1000`

## Examples
### Example 1
- **Input:** `source = "hello", target = "world", rules = [["he","wo"],["llo","rld"]], costs = [3,4]`
- **Output:** `7`
- **Explanation:** Apply `rules[0]` to replace `"he"` with `"wo"` at cost 3, so the string becomes `"wollo"`. 
 Apply `rules[1]` to replace `"llo"` with `"rld"` at cost 4, so the string becomes `"world"`. 
 The total cost is `3 + 4 = 7`.

### Example 2
- **Input:** `source = "cat", target = "dog", rules = [["c*t","dog"]], costs = [2]`
- **Output:** `3`
- **Explanation:** Apply `rules[0]` to replace `"cat"` with `"dog"`. The wildcard `'*'` matches `'a'`, adding 1 to the base cost 2. 
 The total cost is `2 + 1 = 3`.

### Example 3
- **Input:** `source = "test", target = "next", rules = [["*e*t","next"]], costs = [4]`
- **Output:** `6`
- **Explanation:** Apply `rules[0]` to replace `"test"` with `"next"`. The first wildcard matches `'t'` and the second wildcard matches `'s'`, adding 2 to the base cost 4. 
 The total cost is `4 + 2 = 6`.

### Example 4
- **Input:** `source = "ab", target = "bc", rules = [["a*","bd"]], costs = [9]`
- **Output:** `-1`
- **Explanation:** No sequence of rule applications can transform `source` into `target`, so the answer is -1.

## Key Insight
Break down the main problem into overlapping subproblems, storing optimal intermediate states in a DP table or memoization array to avoid re-computation.

## Approach
To solve **Minimum Cost to Convert String III**, we observe the problem requirements and utilize the **Array / General** technique. We decompose the problem into overlapping subproblems using a **Array**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `source = "hello", target = "world", rules = [["he","wo"],["llo","rld"]], costs = [3,4]`.
2. **Processing Steps:** We apply **Memoization & State Transition** using our **DP Table / Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `7`.
4. **Verification:** Apply `rules[0]` to replace `"he"` with `"wo"` at cost 3, so the string becomes `"wollo"`. 
 Apply `rules[1]` to replace `"llo"` with `"rld"` at cost 4, so the string becomes `"world"`. 
 The total cost is `3 + 4 = 7`.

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
var minCost = function(source, target, rules, costs) {
    const n = source.length;
    const INF = 1e15;

    const rulesByLen = Array.from({ length: 21 }, () => []);

    for (let i = 0; i < rules.length; i++) {
        const [pattern, replacement] = rules[i];
        const wildcards = (pattern.match(/\*/g) || []).length;

        rulesByLen[pattern.length].push({
            pattern,
            replacement,
            cost: costs[i] + wildcards
        });
    }

    const dp = Array(n + 1).fill(INF);
    dp[0] = 0;

    for (let i = 0; i < n; i++) {
        if (dp[i] === INF) continue;

        if (source[i] === target[i]) {
            dp[i + 1] = Math.min(dp[i + 1], dp[i]);
        }

        for (let len = 1; len <= 20 && i + len <= n; len++) {
            const src = source.substring(i, i + len);
            const tgt = target.substring(i, i + len);

            if (src === tgt) {
                dp[i + len] = Math.min(dp[i + len], dp[i]);
                continue;
            }

            for (const rule of rulesByLen[len]) {
                if (rule.replacement !== tgt) continue;

                let matches = true;

                for (let j = 0; j < len; j++) {
                    if (rule.pattern[j] !== '*' &&
                        rule.pattern[j] !== src[j]) {
                        matches = false;
                        break;
                    }
                }

                if (matches) {
                    dp[i + len] = Math.min(
                        dp[i + len],
                        dp[i] + rule.cost
                    );
                }
            }
        }
    }

    return dp[n] === INF ? -1 : dp[n];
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
- [2976. Minimum Cost to Convert String I](../../2501-3000/2976-minimum-cost-to-convert-string-i/)
- [2977. Minimum Cost to Convert String II](../../2501-3000/2977-minimum-cost-to-convert-string-ii/)
- [3213. Construct String with Minimum Cost](../../3001-3500/3213-construct-string-with-minimum-cost/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-cost-to-convert-string-iii/)
