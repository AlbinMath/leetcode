# LeetCode 2746: Decremental String Concatenation

**LeetCode Problem #2746 — Decremental String Concatenation**
Solve LeetCode Decremental String Concatenation using Python and Hash Map. This solution finds the optimal result using Complement Lookup / Hash Table Frequency in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Decremental String Concatenation |
| LeetCode | #2746 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | Complement Lookup / Hash Table Frequency |
| Data Structure | Dictionary / Hash Map |
| Pattern | Hash Map |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given a **0-indexed** array `words` containing `n` strings.

Let's define a **join** operation `join(x, y)` between two strings `x` and `y` as concatenating them into `xy`. However, if the last character of `x` is equal to the first character of `y`, one of them is **deleted**.

For example `join("ab", "ba") = "aba"` and `join("ab", "cde") = "abcde"`.

You are to perform `n - 1` **join** operations. Let `str_0 = words[0]`. Starting from `i = 1` up to `i = n - 1`, for the `i^th` operation, you can do one of the following:

Make `str_i = join(str_i - 1, words[i])` 
 Make `str_i = join(words[i], str_i - 1)`

Your task is to **minimize** the length of `str_n - 1`.

Return *an integer denoting the minimum possible length of* `str_n - 1`.

## Constraints
- `1 <= words.length <= 1000`
- `1 <= words[i].length <= 50`
- Each character in `words[i]` is an English lowercase letter

## Examples
### Example 1
- **Input:** `words = ["aa","ab","bc"]`
- **Output:** `4`
- **Explanation:** In this example, we can perform join operations in the following order to minimize the length of str_2: 
str_0 = "aa"
str_1 = join(str_0, "ab") = "aab"
str_2 = join(str_1, "bc") = "aabc" 
It can be shown that the minimum possible length of str_2 is 4.

### Example 2
- **Input:** `words = ["ab","b"]`
- **Output:** `2`
- **Explanation:** In this example, str_0 = "ab", there are two ways to get str_1: 
join(str_0, "b") = "ab" or join("b", str_0) = "bab". 
The first string, "ab", has the minimum length. Hence, the answer is 2.

### Example 3
- **Input:** `words = ["aaa","c","aba"]`
- **Output:** `6`
- **Explanation:** In this example, we can perform join operations in the following order to minimize the length of str_2: 
str_0 = "aaa"
str_1 = join(str_0, "c") = "aaac"
str_2 = join("aba", str_1) = "abaaac"
It can be shown that the minimum possible length of str_2 is 6.

## Key Insight
Store previously seen elements or their frequencies in a hash map to achieve instant $O(1)$ lookup rather than nested $O(n^2)$ iterations.

## Approach
To solve **Decremental String Concatenation**, we observe the problem requirements and utilize the **Array / General** technique. By maintaining a **Array**, we can store elements and their corresponding indices or frequencies. This allows us to look up complements or past values in $O(1)$ time instead of scanning through nested iterations.

## Algorithm
1. Initialize a **Array** to record observed values and indices.
2. Iterate through elements, querying the hash map for complementary conditions.
3. Insert the current element into the hash map if no match is found.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `words = ["aa","ab","bc"]`.
2. **Processing Steps:** We apply **Complement Lookup / Hash Table Frequency** using our **Dictionary / Hash Map**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `4`.
4. **Verification:** In this example, we can perform join operations in the following order to minimize the length of str_2: 
str_0 = "aa"
str_1 = join(str_0, "ab") = "aab"
str_2 = join(str_1, "bc") = "aabc" 
It can be shown that the minimum possible length of str_2 is 4.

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
from typing import List

class Solution:
    def minimizeConcatenatedLength(self, words: List[str]) -> int:
        dp = {(words[0][0], words[0][-1]): len(words[0])}
        for w in words[1:]:
            a, b, m = w[0], w[-1], len(w)
            nxt = {}
            for (f, l), L in dp.items():
                # join(str, w)
                key = (f, b)
                val = L + m - (1 if l == a else 0)
                if val < nxt.get(key, float('inf')):
                    nxt[key] = val
                # join(w, str)
                key = (a, l)
                val = L + m - (1 if b == f else 0)
                if val < nxt.get(key, float('inf')):
                    nxt[key] = val
            dp = nxt
        return min(dp.values())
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
- [30. Substring with Concatenation of All Words](../../0001-0500/0030-substring-with-concatenation-of-all-words/)
- [1191. K-Concatenation Maximum Sum](../../1001-1500/1191-k-concatenation-maximum-sum/)
- [1640. Check Array Formation Through Concatenation](../../1501-2000/1640-check-array-formation-through-concatenation/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/decremental-string-concatenation/)
