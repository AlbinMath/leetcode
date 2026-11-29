# LeetCode 3213: Construct String with Minimum Cost

**LeetCode Problem #3213 — Construct String with Minimum Cost**
Solve LeetCode Construct String with Minimum Cost using JavaScript and Two Pointers. This solution finds the optimal result using Two Pointer Convergence & Scanning in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Construct String with Minimum Cost |
| LeetCode | #3213 |
| Difficulty | Hard |
| Language | JavaScript |
| Algorithm | Two Pointer Convergence & Scanning |
| Data Structure | Array |
| Pattern | Two Pointers |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a string `target`, an array of strings `words`, and an integer array `costs`, both arrays of the same length.

Imagine an empty string `s`.

You can perform the following operation any number of times (including **zero**):

Choose an index `i` in the range `[0, words.length - 1]`. 
 Append `words[i]` to `s`. 
 The cost of operation is `costs[i]`.

Return the **minimum** cost to make `s` equal to `target`. If it's not possible, return `-1`.

## Constraints
- `1 <= target.length <= 5 * 10^4`
- `1 <= words.length == costs.length <= 5 * 10^4`
- `1 <= words[i].length <= target.length`
- The total sum of `words[i].length` is less than or equal to `5 * 10^4`.
- `target` and `words[i]` consist only of lowercase English letters.
- `1 <= costs[i] <= 10^4`

## Examples
### Example 1
- **Input:** `target = "abcdef", words = ["abdef","abc","d","def","ef"], costs = [100,1,1,10,5]`
- **Output:** `7`
- **Explanation:** The minimum cost can be achieved by performing the following operations: 

 
 Select index 1 and append `"abc"` to `s` at a cost of 1, resulting in `s = "abc"`. 
 Select index 2 and append `"d"` to `s` at a cost of 1, resulting in `s = "abcd"`. 
 Select index 4 and append `"ef"` to `s` at a cost of 5, resulting in `s = "abcdef"`.

### Example 2
- **Input:** `target = "aaaa", words = ["z","zz","zzz"], costs = [1,10,100]`
- **Output:** `-1`
- **Explanation:** It is impossible to make `s` equal to `target`, so we return -1.

## Key Insight
Use two pointers moving toward each other or in parallel to process elements in a single pass without quadratic nested loops.

## Approach
To solve **Construct String with Minimum Cost**, we observe the problem requirements and utilize the **Array / General** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `target = "abcdef", words = ["abdef","abc","d","def","ef"], costs = [100,1,1,10,5]`.
2. **Processing Steps:** We apply **Two Pointer Convergence & Scanning** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `7`.
4. **Verification:** The minimum cost can be achieved by performing the following operations: 

 
 Select index 1 and append `"abc"` to `s` at a cost of 1, resulting in `s = "abc"`. 
 Select index 2 and append `"d"` to `s` at a cost of 1, resulting in `s = "abcd"`. 
 Select index 4 and append `"ef"` to `s` at a cost of 5, resulting in `s = "abcdef"`.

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
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var minimumCost = function(target, words, costs) {
    const n = target.length;
    const maxNodes = words.reduce(
        (sum, word) => sum + word.length, 1
    );

    const next = new Int32Array(maxNodes * 26);
    next.fill(-1);

    const fail = new Int32Array(maxNodes);
    const out = new Int32Array(maxNodes);
    const depth = new Int32Array(maxNodes);
    const terminalCost = new Float64Array(maxNodes);
    terminalCost.fill(Infinity);

    let nodes = 1;

    for (let i = 0; i < words.length; i++) {
        const word = words[i];
        let node = 0;

        for (let j = 0; j < word.length; j++) {
            const c = word.charCodeAt(j) - 97;
            const index = node * 26 + c;

            if (next[index] === -1) {
                next[index] = nodes;
                depth[nodes] = depth[node] + 1;
                nodes++;
            }

            node = next[index];
        }

        terminalCost[node] = Math.min(
            terminalCost[node],
            costs[i]
        );
    }

    const queue = new Int32Array(nodes);
    let head = 0;
    let tail = 0;

    for (let c = 0; c < 26; c++) {
        const child = next[c];

        if (child !== -1) {
            queue[tail++] = child;
        } else {
            next[c] = 0;
        }
    }

    while (head < tail) {
        const node = queue[head++];

        for (let c = 0; c < 26; c++) {
            const index = node * 26 + c;
            const child = next[index];

            if (child !== -1) {
                const f = fail[node];
                const failureNode = next[f * 26 + c];

                fail[child] = failureNode;

                out[child] =
                    terminalCost[failureNode] !== Infinity
                        ? failureNode
                        : out[failureNode];

                queue[tail++] = child;
            } else {
                next[index] = next[fail[node] * 26 + c];
            }
        }
    }

    const dp = new Float64Array(n + 1);
    dp.fill(Infinity);
    dp[0] = 0;

    let state = 0;

    for (let i = 0; i < n; i++) {
        const c = target.charCodeAt(i) - 97;

        state = next[state * 26 + c];

        const end = i + 1;

        let node = terminalCost[state] !== Infinity
            ? state
            : out[state];

        while (node !== 0) {
            const len = depth[node];
            const start = end - len;

            if (dp[start] !== Infinity) {
                dp[end] = Math.min(
                    dp[end],
                    dp[start] + terminalCost[node]
                );
            }

            node = out[node];
        }
    }

    return dp[n] === Infinity ? -1 : dp[n];
};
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
- [2976. Minimum Cost to Convert String I](../../2501-3000/2976-minimum-cost-to-convert-string-i/)
- [2977. Minimum Cost to Convert String II](../../2501-3000/2977-minimum-cost-to-convert-string-ii/)
- [3864. Minimum Cost to Partition a Binary String](../../3501-4000/3864-minimum-cost-to-partition-a-binary-string/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/construct-string-with-minimum-cost/)
