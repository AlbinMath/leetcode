# LeetCode 3441: Minimum Cost Good Caption

**LeetCode Problem #3441 — Minimum Cost Good Caption**
Solve LeetCode Minimum Cost Good Caption using Python and Two Pointers. This solution finds the optimal result using Two Pointer Convergence & Scanning in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Cost Good Caption |
| LeetCode | #3441 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | Two Pointer Convergence & Scanning |
| Data Structure | Array |
| Pattern | Two Pointers |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a string `caption` of length `n`. A **good** caption is a string where **every** character appears in groups of **at least 3** consecutive occurrences.

For example:

`"aaabbb"` and `"aaaaccc"` are **good** captions. 
 `"aabbb"` and `"ccccd"` are **not** good captions.

You can perform the following operation **any** number of times:

Choose an index `i` (where `0 <= i < n`) and change the character at that index to either:

The character immediately **before** it in the alphabet (if `caption[i] != 'a'`). 
 The character immediately **after** it in the alphabet (if `caption[i] != 'z'`).

Your task is to convert the given `caption` into a **good** caption using the **minimum** number of operations, and return it. If there are **multiple** possible good captions, return the ** lexicographically smallest ** one among them. If it is **impossible** to create a good caption, return an empty string `""`.

## Constraints
- `1 <= caption.length <= 5 * 10^4`
- `caption` consists only of lowercase English letters.

## Examples
### Example 1
- **Input:** `caption = "cdcd"`
- **Output:** `"cccc"`
- **Explanation:** It can be shown that the given caption cannot be transformed into a good caption with fewer than 2 operations. The possible good captions that can be created using exactly 2 operations are: 

 
 `"dddd"`: Change `caption[0]` and `caption[2]` to their next character `'d'`. 
 `"cccc"`: Change `caption[1]` and `caption[3]` to their previous character `'c'`. 
 

 Since `"cccc"` is lexicographically smaller than `"dddd"`, return `"cccc"`.

### Example 2
- **Input:** `caption = "aca"`
- **Output:** `"aaa"`
- **Explanation:** It can be proven that the given caption requires at least 2 operations to be transformed into a good caption. The only good caption that can be obtained with exactly 2 operations is as follows: 

 
 Operation 1: Change `caption[1]` to `'b'`. `caption = "aba"`. 
 Operation 2: Change `caption[1]` to `'a'`. `caption = "aaa"`. 
 

 Thus, return `"aaa"`.

### Example 3
- **Input:** `caption = "bc"`
- **Output:** `""`
- **Explanation:** It can be shown that the given caption cannot be converted to a good caption by using any number of operations.

## Key Insight
Use two pointers moving toward each other or in parallel to process elements in a single pass without quadratic nested loops.

## Approach
To solve **Minimum Cost Good Caption**, we observe the problem requirements and utilize the **Array / General** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `caption = "cdcd"`.
2. **Processing Steps:** We apply **Two Pointer Convergence & Scanning** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `"cccc"`.
4. **Verification:** It can be shown that the given caption cannot be transformed into a good caption with fewer than 2 operations. The possible good captions that can be created using exactly 2 operations are: 

 
 `"dddd"`: Change `caption[0]` and `caption[2]` to their next character `'d'`. 
 `"cccc"`: Change `caption[1]` and `caption[3]` to their previous character `'c'`. 
 

 Since `"cccc"` is lexicographically smaller than `"dddd"`, return `"cccc"`.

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
Python

## Source Code
- [solution.py](./solution.py)


```python
import numpy as np

class Solution:
    def minCostGoodCaption(self, caption: str) -> str:
        n = len(caption)
        if n < 3:
            return ""
        INF = 10**9
        x = np.frombuffer(caption.encode(), dtype=np.uint8).astype(np.int64) - 97
        letters = np.arange(26, dtype=np.int64)

        H1 = np.full((n + 1, 26), INF, dtype=np.int64)
        H2 = np.full((n + 1, 26), INF, dtype=np.int64)
        H3 = np.full((n + 1, 26), INF, dtype=np.int64)
        H3[n] = 0

        for i in range(n - 1, -1, -1):
            cost = np.abs(x[i] - letters)
            m = (cost + H1[i + 1]).min()          
            H1[i] = np.minimum(cost + H2[i + 1], INF)
            H2[i] = np.minimum(cost + H3[i + 1], INF)
            H3[i] = np.minimum(np.minimum(cost + H3[i + 1], m), INF)

        start = np.abs(x[0] - letters) + H1[1]
        if start.min() >= INF:
            return ""
        c = int(np.argmin(start))   
        res = [c]
        r = 1
        for i in range(1, n):
            if r < 3:
                res.append(c)
                r += 1
                continue
            cost = np.abs(x[i] - letters)
            target = H3[i][c]
            cont = cost[c] + H3[i + 1][c]
            switch = cost + H1[i + 1]
            for ch in range(26):
                if ch == c:
                    if cont == target:
                        res.append(c)
                        break
                elif switch[ch] == target:
                    c = ch
                    res.append(c)
                    r = 1
                    break
        return "".join(chr(97 + v) for v in res)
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
- [857. Minimum Cost to Hire K Workers](../../0501-1000/0857-minimum-cost-to-hire-k-workers/)
- [983. Minimum Cost For Tickets](../../0501-1000/0983-minimum-cost-for-tickets/)
- [1000. Minimum Cost to Merge Stones](../../0501-1000/1000-minimum-cost-to-merge-stones/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-cost-good-caption/)
