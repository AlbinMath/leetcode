# LeetCode 2325: Decode the Message

**LeetCode Problem #2325 — Decode the Message**
Solve LeetCode Decode the Message using Python and Dynamic Programming. This solution finds the optimal result using Memoization & State Transition in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Decode the Message |
| LeetCode | #2325 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | Memoization & State Transition |
| Data Structure | DP Table / Array |
| Pattern | Dynamic Programming |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given the strings `key` and `message`, which represent a cipher key and a secret message, respectively. The steps to decode `message` are as follows:

Use the **first** appearance of all 26 lowercase English letters in `key` as the **order** of the substitution table. 
 Align the substitution table with the regular English alphabet. 
 Each letter in `message` is then **substituted** using the table. 
 Spaces `' '` are transformed to themselves.

For example, given `key = " **hap** p **y** **bo** y"` (actual key would have **at least one** instance of each letter in the alphabet), we have the partial substitution table of (`'h' -> 'a'`, `'a' -> 'b'`, `'p' -> 'c'`, `'y' -> 'd'`, `'b' -> 'e'`, `'o' -> 'f'`).

Return *the decoded message*.

## Constraints
- `26 <= key.length <= 2000`
- `key` consists of lowercase English letters and `' '`.
- `key` contains every letter in the English alphabet (`'a'` to `'z'`) **at least once**.
- `1 <= message.length <= 2000`
- `message` consists of lowercase English letters and `' '`.

## Examples
### Example 1
- **Input:** `key = "the quick brown fox jumps over the lazy dog", message = "vkbs bs t suepuv"`
- **Output:** `"this is a secret"`
- **Explanation:** The diagram above shows the substitution table.
It is obtained by taking the first appearance of each letter in "

### Example 2
- **Input:** `key = "eljuxhpwnyrdgtqkviszcfmabo", message = "zwx hnfx lqantp mnoeius ycgk vcnjrdb"`
- **Output:** `"the five boxing wizards jump quickly"`
- **Explanation:** The diagram above shows the substitution table.
It is obtained by taking the first appearance of each letter in "

## Key Insight
Break down the main problem into overlapping subproblems, storing optimal intermediate states in a DP table or memoization array to avoid re-computation.

## Approach
To solve **Decode the Message**, we observe the problem requirements and utilize the **Array / General** technique. We decompose the problem into overlapping subproblems using a **Array**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `key = "the quick brown fox jumps over the lazy dog", message = "vkbs bs t suepuv"`.
2. **Processing Steps:** We apply **Memoization & State Transition** using our **DP Table / Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `"this is a secret"`.
4. **Verification:** The diagram above shows the substitution table.
It is obtained by taking the first appearance of each letter in "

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
Python

## Source Code
- [solution.py](./solution.py)


```python
class Solution:
    def decodeMessage(self, key: str, message: str) -> str:
        table = {' ': ' '}
        nxt = 0
        for c in key:
            if c not in table:
                table[c] = chr(97 + nxt)
                nxt += 1
        return "".join(table[c] for c in message)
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
- [2468. Split Message Based on Limit](../../2001-2500/2468-split-message-based-on-limit/)
- [3295. Report Spam Message](../../3001-3500/3295-report-spam-message/)
- [91. Decode Ways](../../0001-0500/0091-decode-ways/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/decode-the-message/)
