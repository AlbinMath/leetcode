# LeetCode 4091: Count Magical Substring Pairs II

**LeetCode Problem #4091 — Count Magical Substring Pairs II**
Solve LeetCode Count Magical Substring Pairs II using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count Magical Substring Pairs II |
| LeetCode | #4091 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a string `s` of length `n` consisting of lowercase English letters.

For every triplet of indices `(i, j, k)` satisfying `0 <= i <= j < k < n`, define:

`s1 = s[i..j]` 
 `s2 = s[j + 1..k]`

A pair of ** substrings ** `(s1, s2)` is called **magical** if the number of **distinct** characters in `s1` is **equal** to the number of **distinct** characters in `s2`.

Return the number of **triplets** `(i, j, k)` for which `(s1, s2)` is a **magical** pair.

## Constraints
- `2 <= s.length <= 10^5`
- `s` consists of lowercase English letters.

## Examples
### Example 1
- **Input:** `s = "aba"`
- **Output:** `2`
- **Explanation:** There are 2 valid triplets: 

 
 
 
 No. 
 `(i, j, k)` 
 `s1` 
 `s2` 
 `distinct(s1)` 
 `distinct(s2)` 
 
 
 
 
 1 
 (0, 0, 1) 
 "a" 
 "b" 
 1 
 1 
 
 
 2 
 (1, 1, 2) 
 "b" 
 "a" 
 1 
 1

### Example 2
- **Input:** `s = "kkk"`
- **Output:** `4`
- **Explanation:** There are 4 valid triplets: 

 
 
 
 No. 
 `(i, j, k)` 
 `s1` 
 `s2` 
 `distinct(s1)` 
 `distinct(s2)` 
 
 
 
 
 1 
 (0, 0, 1) 
 "k" 
 "k" 
 1 
 1 
 
 
 2 
 (0, 0, 2) 
 "k" 
 "kk" 
 1 
 1 
 
 
 3 
 (0, 1, 2) 
 "kk" 
 "k" 
 1 
 1 
 
 
 4 
 (1, 1, 2) 
 "k" 
 "k" 
 1 
 1

### Example 3
- **Input:** `s = "abcac"`
- **Output:** `7`
- **Explanation:** There are 7 valid triplets: 

 
 
 
 No. 
 `(i, j, k)` 
 `s1` 
 `s2` 
 `distinct(s1)` 
 `distinct(s2)` 
 
 
 
 
 1 
 (0, 0, 1) 
 "a" 
 "b" 
 1 
 1 
 
 
 2 
 (1, 1, 2) 
 "b" 
 "c" 
 1 
 1 
 
 
 3 
 (2, 2, 3) 
 "c" 
 "a" 
 1 
 1 
 
 
 4 
 (3, 3, 4) 
 "a" 
 "c" 
 1 
 1 
 
 
 5 
 (0, 1, 3) 
 "ab" 
 "ca" 
 2 
 2 
 
 
 6 
 (0, 1, 4) 
 "ab" 
 "cac" 
 2 
 2 
 
 
 7 
 (1, 2, 4) 
 "bc" 
 "ac" 
 2 
 2

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Count Magical Substring Pairs II**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s = "aba"`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `2`.
4. **Verification:** There are 2 valid triplets: 

 
 
 
 No. 
 `(i, j, k)` 
 `s1` 
 `s2` 
 `distinct(s1)` 
 `distinct(s2)` 
 
 
 
 
 1 
 (0, 0, 1) 
 "a" 
 "b" 
 1 
 1 
 
 
 2 
 (1, 1, 2) 
 "b" 
 "a" 
 1 
 1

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
    def countMagicalPairs(self, s: str) -> int:
        n = len(s)
        nums = [ord(ch) - 97 for ch in s]

        right_counts = [[0] * 27 for _ in range(n + 1)]
        
        active = []
        for start in range(n - 1, 0, -1):
            c = nums[start]
            for idx in range(len(active)):
                if active[idx][1] == c:
                    active.pop(idx)
                    break
            active.insert(0, (start, c))

            rc = right_counts[start]
            m = len(active)
            for d in range(1, m):
                rc[d] = active[d][0] - active[d - 1][0]
            rc[m] = n - active[m - 1][0]

        ans = 0
        left_active = []
        for j in range(n - 1):
            c = nums[j]
            for idx in range(len(left_active)):
                if left_active[idx][1] == c:
                    left_active.pop(idx)
                    break
            left_active.insert(0, (j, c))

            rc = right_counts[j + 1]
            m = len(left_active)
            for d in range(1, m):
                left_cnt = left_active[d - 1][0] - left_active[d][0]
                ans += left_cnt * rc[d]
            left_cnt = left_active[m - 1][0] + 1
            ans += left_cnt * rc[m]

        return ans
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
- [4090. Count Magical Substring Pairs I](../../4001-4500/4090-count-magical-substring-pairs-i/)
- [1782. Count Pairs Of Nodes](../../1501-2000/1782-count-pairs-of-nodes/)
- [1803. Count Pairs With XOR in a Range](../../1501-2000/1803-count-pairs-with-xor-in-a-range/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-magical-substring-pairs-ii/)
