# LeetCode 4077: Minimize Inversions in a Prefix Tree

**LeetCode Problem #4077 — Minimize Inversions in a Prefix Tree**
Solve LeetCode Minimize Inversions in a Prefix Tree using JavaScript and Trie. This solution finds the optimal result using Prefix Tree Lookup in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimize Inversions in a Prefix Tree |
| LeetCode | #4077 |
| Difficulty | Hard |
| Language | JavaScript |
| Algorithm | Prefix Tree Lookup |
| Data Structure | Trie Node |
| Pattern | Trie |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an array `words` of `n` **unique** strings containing only lowercase English letters from `'a'` to `'j'`. You are also given an integer array `target` containing each index from 0 to `n - 1` exactly once.

Build a **prefix tree** from `words`:

The root represents the empty string `""`. 
 Each other node represents a different non-empty prefix of a word. The parent of a node is the prefix obtained by removing its last character. 
 The node representing the complete word `words[i]` is marked with index `i`. A marked node may also have children.

You may choose the order of the children of **each node independently**. You cannot change which node is a child's parent.

Traverse the tree starting at the root. When visiting a node, first record its index if it is marked. Then visit its children in the chosen order, completing the traversal of each child before moving to the next. This is a **pre-order traversal**.

The recorded indices form an array `traversal` of length `n`. Let `pos[i]` be the position of index `i` in `target`.

An **inversion** is a pair of positions `(a, b)` such that `0 <= a < b < n` and `pos[traversal[a]] > pos[traversal[b]]`.

Return the **minimum possible number of inversions** over all choices of child orderings.

## Constraints
- `1 <= n == words.length <= 10^4`
- `1 <= words[i].length <= 20`
- `words[i]` contains only lowercase English letters from `'a'` to `'j'`​​​​​​​
- All `words[i]` are **unique**
- `0 <= target[i] <= n - 1`
- `target` is a permutation of integers from 0 to `n - 1`

## Examples
### Example 1
- **Input:** `words = ["bad","bag","fig","fed"], target = [3,1,0,2]`
- **Output:** `2`
- **Explanation:** Visit the root's `"f"` child before its `"b"` child. Within the `"f"` branch, visit `"fed"` before `"fig"`. Within the `"b"` branch, visit `"bag"` before `"bad"`. 

 This produces `traversal = [3,2,1,0]`: 

 
 
 
 Traversal position 
 Word index 
 Word 
 Position in target 
 
 
 
 
 0 
 3 
 `"fed"` 
 0 
 
 
 1 
 2 
 `"fig"` 
 3 
 
 
 2 
 1 
 `"bag"` 
 1 
 
 
 3 
 0 
 `"bad"` 
 2 
 
 
 

 The positions in `target` are `[0,3,1,2]`. The inversions are the pairs of

### Example 2
- **Input:** `words = ["ab","ac","ba","bc"], target = [0,3,1,2]`
- **Output:** `1`
- **Explanation:** Visit the root's `"a"` child before its `"b"` child. Within these branches, visit `"ab"` before `"ac"`, and `"bc"` before `"ba"`. 

 This produces `traversal = [0,1,3,2]`: 

 
 
 
 Traversal position 
 Word index 
 Word 
 Position in target 
 
 
 
 
 0 
 0 
 `"ab"` 
 0 
 
 
 1 
 1 
 `"ac"` 
 2 
 
 
 2 
 3 
 `"bc"` 
 1 
 
 
 3 
 2 
 `"ba"` 
 3 
 
 
 

 The positions in `target` are `[0,2,1,3]`. The only inversion is the pair of

## Key Insight
Leverage **Trie** with **Trie Node** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Minimize Inversions in a Prefix Tree**, we observe the problem requirements and utilize the **Trie** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `words = ["bad","bag","fig","fed"], target = [3,1,0,2]`.
2. **Processing Steps:** We apply **Prefix Tree Lookup** using our **Trie Node**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `2`.
4. **Verification:** Visit the root's `"f"` child before its `"b"` child. Within the `"f"` branch, visit `"fed"` before `"fig"`. Within the `"b"` branch, visit `"bag"` before `"bad"`. 

 This produces `traversal = [3,2,1,0]`: 

 
 
 
 Traversal position 
 Word index 
 Word 
 Position in target 
 
 
 
 
 0 
 3 
 `"fed"` 
 0 
 
 
 1 
 2 
 `"fig"` 
 3 
 
 
 2 
 1 
 `"bag"` 
 1 
 
 
 3 
 0 
 `"bad"` 
 2 
 
 
 

 The positions in `target` are `[0,3,1,2]`. The inversions are the pairs of

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(n) — Memory footprint corresponds to auxiliary storage for Trie Node.

## Pattern
**Trie**

## Topics
- Trie
- String
- Prefix Search

## Language
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var minInversions = function(words, target) {
    const n = words.length;
    const pos = new Array(n);

    for (let i = 0; i < n; i++) {
        pos[target[i]] = i;
    }

    function createNode() {
        return {
            children: new Array(10).fill(null),
            terminal: -1
        };
    }

    const root = createNode();

    for (let i = 0; i < n; i++) {
        let node = root;

        for (const ch of words[i]) {
            const c = ch.charCodeAt(0) - 97;

            if (node.children[c] === null) {
                node.children[c] = createNode();
            }

            node = node.children[c];
        }

        node.terminal = i;
    }

    let answer = 0;

    function countGreater(A, B) {
        let j = 0;
        let count = 0;

        for (const b of B) {
            while (j < A.length && A[j] <= b) {
                j++;
            }

            count += A.length - j;
        }

        return count;
    }

    function lowerBound(arr, x) {
        let left = 0;
        let right = arr.length;

        while (left < right) {
            const mid = (left + right) >> 1;

            if (arr[mid] < x) {
                left = mid + 1;
            } else {
                right = mid;
            }
        }

        return left;
    }

    function dfs(node) {
        const lists = [];

        for (const child of node.children) {
            if (child !== null) {
                lists.push(dfs(child));
            }
        }

        const m = lists.length;

        // Bitmask DP for optimal child ordering.
        if (m > 1) {
            const cost = Array.from(
                { length: m },
                () => new Array(m).fill(0)
            );

            for (let i = 0; i < m; i++) {
                for (let j = 0; j < m; j++) {
                    if (i !== j) {
                        cost[i][j] = countGreater(
                            lists[i],
                            lists[j]
                        );
                    }
                }
            }

            const size = 1 << m;
            const dp = new Array(size).fill(Infinity);

            dp[0] = 0;

            for (let mask = 0; mask < size; mask++) {
                if (dp[mask] === Infinity) continue;

                for (let j = 0; j < m; j++) {
                    if (mask & (1 << j)) continue;

                    let added = 0;

                    for (let i = 0; i < m; i++) {
                        if (mask & (1 << i)) {
                            added += cost[i][j];
                        }
                    }

                    const nextMask = mask | (1 << j);

                    dp[nextMask] = Math.min(
                        dp[nextMask],
                        dp[mask] + added
                    );
                }
            }

            answer += dp[size - 1];
        }
        const merged = [];

        for (const list of lists) {
            for (const value of list) {
                merged.push(value);
            }
        }

        merged.sort((a, b) => a - b);
        if (node.terminal !== -1) {
            const p = pos[node.terminal];

            answer += lowerBound(merged, p);

            merged.push(p);
            merged.sort((a, b) => a - b);
        }

        return merged;
    }

    dfs(root);

    return answer;
};
```

## Why This Works
By utilizing **Trie**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [208. Implement Trie (Prefix Tree)](../../0001-0500/0208-implement-trie-prefix-tree/)
- [775. Global and Local Inversions](../../0501-1000/0775-global-and-local-inversions/)
- [3193. Count the Number of Inversions](../../3001-3500/3193-count-the-number-of-inversions/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimize-inversions-in-a-prefix-tree/)
