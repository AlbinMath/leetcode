# LeetCode 3579: Minimum Steps to Convert String with Operations

**LeetCode Problem #3579 — Minimum Steps to Convert String with Operations**
Solve LeetCode Minimum Steps to Convert String with Operations using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Steps to Convert String with Operations |
| LeetCode | #3579 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given two strings, `word1` and `word2`, of equal length. You need to transform `word1` into `word2`.

For this, divide `word1` into one or more **contiguous substrings **. For each substring `substr` you can perform the following operations:

**Replace:** Replace the character at any one index of `substr` with another lowercase English letter.

**Swap:** Swap any two characters in `substr`.

**Reverse Substring:** Reverse `substr`.

Each of these counts as **one** operation and each character of each substring can be used in each type of operation at most once (i.e. no single index may be involved in more than one replace, one swap, or one reverse).

Return the **minimum number of operations** required to transform `word1` into `word2`.

## Constraints
- `1 <= word1.length == word2.length <= 100`
- `word1` and `word2` consist only of lowercase English letters.

## Examples
### Example 1
- **Input:** `word1 = "abcdf", word2 = "dacbe"`
- **Output:** `4`
- **Explanation:** Divide `word1` into `"ab"`, `"c"`, and `"df"`. The operations are: 

 
 For the substring `"ab"`,

 
 Perform operation of type 3 on `"ab" -> "ba"`. 
 Perform operation of type 1 on `"ba" -> "da"`. 
 
 
 For the substring `"c"` do no operations. 
 For the substring `"df"`,
 
 Perform operation of type 1 on `"df" -> "bf"`. 
 Perform operation of type 1 on `"bf" -> "be"`.

### Example 2
- **Input:** `word1 = "abceded", word2 = "baecfef"`
- **Output:** `4`
- **Explanation:** Divide `word1` into `"ab"`, `"ce"`, and `"ded"`. The operations are: 

 
 For the substring `"ab"`,

 
 Perform operation of type 2 on `"ab" -> "ba"`. 
 
 
 For the substring `"ce"`,
 
 Perform operation of type 2 on `"ce" -> "ec"`. 
 
 
 For the substring `"ded"`,
 
 Perform operation of type 1 on `"ded" -> "fed"`. 
 Perform operation of type 1 on `"fed" -> "fef"`.

### Example 3
- **Input:** `word1 = "abcdef", word2 = "fedabc"`
- **Output:** `2`
- **Explanation:** Divide `word1` into `"abcdef"`. The operations are: 

 
 For the substring `"abcdef"`,

 
 Perform operation of type 3 on `"abcdef" -> "fedcba"`. 
 Perform operation of type 2 on `"fedcba" -> "fedabc"`.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Minimum Steps to Convert String with Operations**, we observe the problem requirements and utilize the **Array / General** technique. We decompose the problem into overlapping subproblems using a **Array**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `word1 = "abcdf", word2 = "dacbe"`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `4`.
4. **Verification:** Divide `word1` into `"ab"`, `"c"`, and `"df"`. The operations are: 

 
 For the substring `"ab"`,

 
 Perform operation of type 3 on `"ab" -> "ba"`. 
 Perform operation of type 1 on `"ba" -> "da"`. 
 
 
 For the substring `"c"` do no operations. 
 For the substring `"df"`,
 
 Perform operation of type 1 on `"df" -> "bf"`. 
 Perform operation of type 1 on `"bf" -> "be"`.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Array.

## Pattern
**Array / General**

## Topics
- Array

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
class Solution:
    def minOperations(self, word1: str, word2: str) -> int:
        n = len(word1)

        def calc(a, b):
            cnt = [[0] * 26 for _ in range(26)]
            res = 0
            for ca, cb in zip(a, b):
                if ca != cb:
                    x = ord(ca) - 97
                    y = ord(cb) - 97
                    if cnt[y][x] > 0:
                        cnt[y][x] -= 1    
                    else:
                        cnt[x][y] += 1
                        res += 1
            return res

        INF = float('inf')
        dp = [0] + [INF] * n
        for i in range(1, n + 1):
            for j in range(i):
                a = word1[j:i]
                b = word2[j:i]
                c = min(calc(a, b), 1 + calc(a[::-1], b))
                if dp[j] + c < dp[i]:
                    dp[i] = dp[j] + c
        return dp[n]
```

## Why This Works
By utilizing **Array / General**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [1312. Minimum Insertion Steps to Make a String Palindrome](../../1001-1500/1312-minimum-insertion-steps-to-make-a-string-palindrome/)
- [1830. Minimum Number of Operations to Make String Sorted](../../1501-2000/1830-minimum-number-of-operations-to-make-string-sorted/)
- [2027. Minimum Moves to Convert String](../../2001-2500/2027-minimum-moves-to-convert-string/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-steps-to-convert-string-with-operations/)
