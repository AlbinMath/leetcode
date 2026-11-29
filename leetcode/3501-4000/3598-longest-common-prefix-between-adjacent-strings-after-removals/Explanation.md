# LeetCode 3598: Longest Common Prefix Between Adjacent Strings After Removals

**LeetCode Problem #3598 — Longest Common Prefix Between Adjacent Strings After Removals**
Solve LeetCode Longest Common Prefix Between Adjacent Strings After Removals using Python and Prefix Sum. This solution finds the optimal result using Prefix Sum Precomputation in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Longest Common Prefix Between Adjacent Strings After Removals |
| LeetCode | #3598 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | Prefix Sum Precomputation |
| Data Structure | Prefix Array |
| Pattern | Prefix Sum |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an array of strings `words`. For each index `i` in the range `[0, words.length - 1]`, perform the following steps:

Remove the element at index `i` from the `words` array. 
 Compute the **length** of the **longest common prefix ** among all **adjacent** pairs in the modified array.

Return an array `answer`, where `answer[i]` is the length of the longest common prefix between the adjacent pairs after removing the element at index `i`. If **no** adjacent pairs remain or if **none** share a common prefix, then `answer[i]` should be 0.

## Constraints
- `1 <= words.length <= 10^5`
- `1 <= words[i].length <= 10^4`
- `words[i]` consists of lowercase English letters.
- The sum of `words[i].length` is smaller than or equal `10^5`.

## Examples
### Example 1
- **Input:** `words = ["jump","run","run","jump","run"]`
- **Output:** `[3,0,0,3,3]`
- **Explanation:** Removing index 0:
 
 `words` becomes `["run", "run", "jump", "run"]` 
 Longest adjacent pair is `["run", "run"]` having a common prefix `"run"` (length 3) 
 
 
 Removing index 1:
 
 `words` becomes `["jump", "run", "jump", "run"]` 
 No adjacent pairs share a common prefix (length 0) 
 
 
 Removing index 2:
 
 `words` becomes `["jump", "run", "jump", "run"]` 
 No adjacent pairs share a common prefix (length 0) 
 
 
 Removing index 3:
 
 `words` becomes `["jump", "run", "run", "run"]` 
 Longest adjacent pair is `["run", "run"]` having a common prefix `"run"` (length 3) 
 
 
 Removing index 4:
 
 words becomes `["jump", "run", "run", "jump"]` 
 Longest adjacent pair is `["run", "run"]` having a common prefix `"run"` (length 3)

### Example 2
- **Input:** `words = ["dog","racer","car"]`
- **Output:** `[0,0,0]`
- **Explanation:** Removing any index results in an answer of 0.

## Key Insight
Leverage **Prefix Sum** with **Prefix Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Longest Common Prefix Between Adjacent Strings After Removals**, we observe the problem requirements and utilize the **Prefix Sum** technique. We iterate through the inputs using **Prefix Sum Precomputation**, leveraging a **Prefix Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Prefix Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `words = ["jump","run","run","jump","run"]`.
2. **Processing Steps:** We apply **Prefix Sum Precomputation** using our **Prefix Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `[3,0,0,3,3]`.
4. **Verification:** Removing index 0:
 
 `words` becomes `["run", "run", "jump", "run"]` 
 Longest adjacent pair is `["run", "run"]` having a common prefix `"run"` (length 3) 
 
 
 Removing index 1:
 
 `words` becomes `["jump", "run", "jump", "run"]` 
 No adjacent pairs share a common prefix (length 0) 
 
 
 Removing index 2:
 
 `words` becomes `["jump", "run", "jump", "run"]` 
 No adjacent pairs share a common prefix (length 0) 
 
 
 Removing index 3:
 
 `words` becomes `["jump", "run", "run", "run"]` 
 Longest adjacent pair is `["run", "run"]` having a common prefix `"run"` (length 3) 
 
 
 Removing index 4:
 
 words becomes `["jump", "run", "run", "jump"]` 
 Longest adjacent pair is `["run", "run"]` having a common prefix `"run"` (length 3)

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(n) — Memory footprint corresponds to auxiliary storage for Prefix Array.

## Pattern
**Prefix Sum**

## Topics
- Prefix Sum
- Array

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
class Solution:
    def longestCommonPrefix(self, words):
        n = len(words)

        def lcp_of(a, b):
            m = min(len(a), len(b))
            k = 0
            while k < m and a[k] == b[k]:
                k += 1
            return k

        if n <= 1:
            return [0] * n

        lcp = [lcp_of(words[j], words[j + 1]) for j in range(n - 1)]

        pre = [0] * (n - 1)
        suf = [0] * (n - 1)
        pre[0] = lcp[0]
        for j in range(1, n - 1):
            pre[j] = max(pre[j - 1], lcp[j])
        suf[n - 2] = lcp[n - 2]
        for j in range(n - 3, -1, -1):
            suf[j] = max(suf[j + 1], lcp[j])

        ans = [0] * n
        for i in range(n):
            best = 0
            if i >= 2:
                best = max(best, pre[i - 2])
            if i + 1 <= n - 2:
                best = max(best, suf[i + 1])
            if 1 <= i <= n - 2:
                best = max(best, lcp_of(words[i - 1], words[i + 1]))
            ans[i] = best
        return ans
```

## Why This Works
By utilizing **Prefix Sum**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [3485. Longest Common Prefix of K Strings After Removal](../../3001-3500/3485-longest-common-prefix-of-k-strings-after-removal/)
- [3561. Resulting String After Adjacent Removals](../../3501-4000/3561-resulting-string-after-adjacent-removals/)
- [3563. Lexicographically Smallest String After Adjacent Removals](../../3501-4000/3563-lexicographically-smallest-string-after-adjacent-removals/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/longest-common-prefix-between-adjacent-strings-after-removals/)
