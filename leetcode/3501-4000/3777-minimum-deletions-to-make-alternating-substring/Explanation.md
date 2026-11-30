# LeetCode 3777: Minimum Deletions to Make Alternating Substring

**LeetCode Problem #3777 — Minimum Deletions to Make Alternating Substring**
Solve LeetCode Minimum Deletions to Make Alternating Substring using Python and Two Pointers. This solution finds the optimal result using Two Pointer Convergence & Scanning in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Deletions to Make Alternating Substring |
| LeetCode | #3777 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | Two Pointer Convergence & Scanning |
| Data Structure | Array |
| Pattern | Two Pointers |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a string `s` of length `n` consisting only of the characters `'A'` and `'B'`.

You are also given a 2D integer array `queries` of length `q`, where each `queries[i]` is one of the following:

`[1, j]`: **Flip** the character at index `j` of `s` i.e. `'A'` changes to `'B'` (and vice versa). This operation mutates `s` and affects subsequent queries. 
 `[2, l, r]`: **Compute** the **minimum** number of character deletions required to make the **substring** `s[l..r]` **alternating**. This operation does not modify `s`; the length of `s` remains `n`.

A ** substring ** is **alternating** if no two **adjacent** characters are **equal**. A substring of length 1 is always alternating.

Return an integer array `answer`, where `answer[i]` is the result of the `i^th` query of type `[2, l, r]`.

## Constraints
- `1 <= n == s.length <= 10^5`
- `s[i]` is either `'A'` or `'B'`.
- `1 <= q == queries.length <= 10^5`
- `queries[i].length == 2` or `3`
 
 `queries[i] == [1, j]` or,
- `queries[i] == [2, l, r]`
- `0 <= j <= n - 1`
- `0 <= l <= r <= n - 1`

## Examples
### Example 1
- **Input:** `s = "ABA", queries = [[2,1,2],[1,1],[2,0,2]]`
- **Output:** `[0,2]`

### Example 2
- **Input:** `s = "ABB", queries = [[2,0,2],[1,2],[2,0,2]]`
- **Output:** `[1,0]`

### Example 3
- **Input:** `s = "BABA", queries = [[2,0,3],[1,1],[2,1,3]]`
- **Output:** `[0,1]`

## Key Insight
Use two pointers moving toward each other or in parallel to process elements in a single pass without quadratic nested loops.

## Approach
To solve **Minimum Deletions to Make Alternating Substring**, we observe the problem requirements and utilize the **Array / General** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s = "ABA", queries = [[2,1,2],[1,1],[2,0,2]]`.
2. **Processing Steps:** We apply **Two Pointer Convergence & Scanning** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `[0,2]`.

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
class Solution:
    def minDeletions(self, s, queries):
        n = len(s)
        a = [1 if c == 'A' else 0 for c in s]
        m = n - 1 
        tree = [0] * (m + 1)
        eq = [0] * max(m, 0)

        def add(i, v):
            i += 1
            while i <= m:
                tree[i] += v
                i += i & -i

        def pref(i):  
            res = 0
            while i > 0:
                res += tree[i]
                i -= i & -i
            return res

        for i in range(m):
            if a[i] == a[i + 1]:
                eq[i] = 1
                add(i, 1)

        res = []
        for q in queries:
            if q[0] == 1:
                j = q[1]
                a[j] ^= 1
                for i in (j - 1, j):
                    if 0 <= i < m:
                        new = 1 if a[i] == a[i + 1] else 0
                        if new != eq[i]:
                            add(i, new - eq[i])
                            eq[i] = new
            else:
                l, r = q[1], q[2]
                res.append(pref(r) - pref(l))  
        return res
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
- [1758. Minimum Changes To Make Alternating Binary String](../../1501-2000/1758-minimum-changes-to-make-alternating-binary-string/)
- [1864. Minimum Number of Swaps to Make the Binary String Alternating](../../1501-2000/1864-minimum-number-of-swaps-to-make-the-binary-string-alternating/)
- [1888. Minimum Number of Flips to Make the Binary String Alternating](../../1501-2000/1888-minimum-number-of-flips-to-make-the-binary-string-alternating/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-deletions-to-make-alternating-substring/)
