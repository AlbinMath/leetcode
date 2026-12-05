# LeetCode 2901: Longest Unequal Adjacent Groups Subsequence II

**LeetCode Problem #2901 — Longest Unequal Adjacent Groups Subsequence II**
Solve LeetCode Longest Unequal Adjacent Groups Subsequence II using JavaScript and Dynamic Programming. This solution finds the optimal result using Memoization & State Transition in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Longest Unequal Adjacent Groups Subsequence II |
| LeetCode | #2901 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | Memoization & State Transition |
| Data Structure | DP Table / Array |
| Pattern | Dynamic Programming |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given a string array `words`, and an array `groups`, both arrays having length `n`.

The **hamming distance** between two strings of equal length is the number of positions at which the corresponding characters are **different**.

You need to select the **longest** subsequence from an array of indices `[0, 1, ..., n - 1]`, such that for the subsequence denoted as `[i_0, i_1, ..., i_k-1]` having length `k`, the following holds:

For **adjacent** indices in the subsequence, their corresponding groups are **unequal**, i.e., `groups[i_j] != groups[i_j+1]`, for each `j` where `0 < j + 1 < k`. 
 `words[i_j]` and `words[i_j+1]` are **equal** in length, and the **hamming distance** between them is `1`, where `0 < j + 1 < k`, for all indices in the subsequence.

Return *a string array containing the words corresponding to the indices **(in order)** in the selected subsequence*. If there are multiple answers, return *any of them*.

**Note:** strings in `words` may be **unequal** in length.

## Constraints
- `1 <= n == words.length == groups.length <= 1000`
- `1 <= words[i].length <= 10`
- `1 <= groups[i] <= n`
- `words` consists of **distinct** strings.
- `words[i]` consists of lowercase English letters.

## Examples
### Example 1
- **Input:** `words = ["bab","dab","cab"], groups = [1,2,2]`
- **Output:** `["bab","cab"]`
- **Explanation:** A subsequence that can be selected is `[0,2]`. 

 
 `groups[0] != groups[2]` 
 `words[0].length == words[2].length`, and the hamming distance between them is 1. 
 

 So, a valid answer is `[words[0],words[2]] = ["bab","cab"]`. 

 Another subsequence that can be selected is `[0,1]`. 

 
 `groups[0] != groups[1]` 
 `words[0].length == words[1].length`, and the hamming distance between them is `1`. 
 

 So, another valid answer is `[words[0],words[1]] = ["bab","dab"]`. 

 It can be shown that the length of the longest subsequence of indices that satisfies the conditions is `2`.

### Example 2
- **Input:** `words = ["a","b","c","d"], groups = [1,2,3,4]`
- **Output:** `["a","b","c","d"]`
- **Explanation:** We can select the subsequence `[0,1,2,3]`. 

 It satisfies both conditions. 

 Hence, the answer is `[words[0],words[1],words[2],words[3]] = ["a","b","c","d"]`. 

 It has the longest length among all subsequences of indices that satisfy the conditions. 

 Hence, it is the only answer.

## Key Insight
Break down the main problem into overlapping subproblems, storing optimal intermediate states in a DP table or memoization array to avoid re-computation.

## Approach
To solve **Longest Unequal Adjacent Groups Subsequence II**, we observe the problem requirements and utilize the **Dynamic Programming** technique. We decompose the problem into overlapping subproblems using a **DP Table / Array**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `words = ["bab","dab","cab"], groups = [1,2,2]`.
2. **Processing Steps:** We apply **Memoization & State Transition** using our **DP Table / Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `["bab","cab"]`.
4. **Verification:** A subsequence that can be selected is `[0,2]`. 

 
 `groups[0] != groups[2]` 
 `words[0].length == words[2].length`, and the hamming distance between them is 1. 
 

 So, a valid answer is `[words[0],words[2]] = ["bab","cab"]`. 

 Another subsequence that can be selected is `[0,1]`. 

 
 `groups[0] != groups[1]` 
 `words[0].length == words[1].length`, and the hamming distance between them is `1`. 
 

 So, another valid answer is `[words[0],words[1]] = ["bab","dab"]`. 

 It can be shown that the length of the longest subsequence of indices that satisfies the conditions is `2`.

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
var getWordsInLongestSubsequence = function(words, groups) {
    const n = words.length;

    const dp = new Array(n).fill(1);
    const parent = new Array(n).fill(-1);

    function isValid(a, b) {
        if (a.length !== b.length) {
            return false;
        }

        let differences = 0;

        for (let i = 0; i < a.length; i++) {
            if (a[i] !== b[i]) {
                differences++;
            }
            if (differences > 1) {
                return false;
            }
        }

        return differences === 1;
    }
    let maxLength = 1;
    let lastIndex = 0;

    for (let i = 0; i < n; i++) {
        for (let j = 0; j < i; j++) {

            if (groups[i] === groups[j]) {
                continue;
            }

            if (!isValid(words[i], words[j])) {
                continue;
            }

            if (dp[j] + 1 > dp[i]) {
                dp[i] = dp[j] + 1;
                parent[i] = j;
            }
        }

        if (dp[i] > maxLength) {
            maxLength = dp[i];
            lastIndex = i;
        }
    }

    const answer = [];

    while (lastIndex !== -1) {
        answer.push(words[lastIndex]);
        lastIndex = parent[lastIndex];
    }
    answer.reverse();

    return answer;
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
- [2900. Longest Unequal Adjacent Groups Subsequence I](../../2501-3000/2900-longest-unequal-adjacent-groups-subsequence-i/)
- [3409. Longest Subsequence With Decreasing Adjacent Difference](../../3001-3500/3409-longest-subsequence-with-decreasing-adjacent-difference/)
- [2246. Longest Path With Different Adjacent Characters](../../2001-2500/2246-longest-path-with-different-adjacent-characters/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/longest-unequal-adjacent-groups-subsequence-ii/)
