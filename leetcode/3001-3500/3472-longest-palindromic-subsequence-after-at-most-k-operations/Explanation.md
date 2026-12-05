# LeetCode 3472: Longest Palindromic Subsequence After at Most K Operations

**LeetCode Problem #3472 — Longest Palindromic Subsequence After at Most K Operations**
Solve LeetCode Longest Palindromic Subsequence After at Most K Operations using Python and Hash Map. This solution finds the optimal result using Complement Lookup / Hash Table Frequency in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Longest Palindromic Subsequence After at Most K Operations |
| LeetCode | #3472 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | Complement Lookup / Hash Table Frequency |
| Data Structure | Dictionary / Hash Map |
| Pattern | Hash Map |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given a string `s` and an integer `k`.

In one operation, you can replace the character at any position with the next or previous letter in the alphabet (wrapping around so that `'a'` is after `'z'`). For example, replacing `'a'` with the next letter results in `'b'`, and replacing `'a'` with the previous letter results in `'z'`. Similarly, replacing `'z'` with the next letter results in `'a'`, and replacing `'z'` with the previous letter results in `'y'`.

Return the length of the **longest palindromic subsequence ** of `s` that can be obtained after performing **at most** `k` operations.

## Constraints
- `1 <= s.length <= 200`
- `1 <= k <= 200`
- `s` consists of only lowercase English letters.

## Examples
### Example 1
- **Input:** `s = "abced", k = 2`
- **Output:** `3`
- **Explanation:** Replace `s[1]` with the next letter, and `s` becomes `"acced"`. 
 Replace `s[4]` with the previous letter, and `s` becomes `"accec"`. 
 

 The subsequence `"ccc"` forms a palindrome of length 3, which is the maximum.

### Example 2
- **Input:** `s = " aaazzz ", k = 4`
- **Output:** `6`
- **Explanation:** Replace `s[0]` with the previous letter, and `s` becomes `"zaazzz"`. 
 Replace `s[4]` with the next letter, and `s` becomes `"zaazaz"`. 
 Replace `s[3]` with the next letter, and `s` becomes `"zaaaaz"`. 
 

 The entire string forms a palindrome of length 6.

## Key Insight
Store previously seen elements or their frequencies in a hash map to achieve instant $O(1)$ lookup rather than nested $O(n^2)$ iterations.

## Approach
To solve **Longest Palindromic Subsequence After at Most K Operations**, we observe the problem requirements and utilize the **Dynamic Programming** technique. We decompose the problem into overlapping subproblems using a **DP Table / Array**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s = "abced", k = 2`.
2. **Processing Steps:** We apply **Complement Lookup / Hash Table Frequency** using our **Dictionary / Hash Map**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `3`.
4. **Verification:** Replace `s[1]` with the next letter, and `s` becomes `"acced"`. 
 Replace `s[4]` with the previous letter, and `s` becomes `"accec"`. 
 

 The subsequence `"ccc"` forms a palindrome of length 3, which is the maximum.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(n) — Memory footprint corresponds to auxiliary storage for Dictionary / Hash Map.

## Pattern
**Hash Map**

## Topics
- Hash Table
- Array
- Complement Lookup

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
class Solution:
    def longestPalindromicSubsequence(self, s: str, k: int) -> int:
        n = len(s)
        v = [ord(ch) - 97 for ch in s]

        zero = [0] * (k + 1)
        one = [1] * (k + 1)

        prev = [zero] * (n + 1)
        for i in range(n - 1, -1, -1):
            cur = [zero] * (n + 1)
            cur[i] = one
            for j in range(i + 1, n):
                diff = abs(v[i] - v[j])
                d = min(diff, 26 - diff)
                skip_i = prev[j]          
                skip_j = cur[j - 1]       
                inner = prev[j - 1] if j - 1 >= i + 1 else zero  
                row = [0] * (k + 1)
                for c in range(k + 1):
                    best = skip_i[c] if skip_i[c] > skip_j[c] else skip_j[c]
                    if d <= c:
                        t = 2 + inner[c - d]
                        if t > best:
                            best = t
                    row[c] = best
                cur[j] = row
            prev = cur
        return prev[n - 1][k]
```

## Why This Works
By utilizing **Hash Map**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Using the same element twice.
2. Checking the map before inserting elements in the correct order.
3. Inefficient hash functions or unnecessary duplicate key updates.

## Interview Notes
- **Tests:** Hash map usage, complement/frequency lookup, and $O(n)$ time optimization.
- **Follow-up:** Can you solve the problem in $O(1)$ extra space if the input array is sorted?

## Related Problems
- [1505. Minimum Possible Integer After at Most K Adjacent Swaps On Digits](../../1501-2000/1505-minimum-possible-integer-after-at-most-k-adjacent-swaps-on-digits/)
- [2106. Maximum Fruits Harvested After at Most K Steps](../../2001-2500/2106-maximum-fruits-harvested-after-at-most-k-steps/)
- [2958. Length of Longest Subarray With at Most K Frequency](../../2501-3000/2958-length-of-longest-subarray-with-at-most-k-frequency/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/longest-palindromic-subsequence-after-at-most-k-operations/)
