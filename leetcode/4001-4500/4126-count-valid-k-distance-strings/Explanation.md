# LeetCode 4126: Count Valid K-Distance Strings

**LeetCode Problem #4126 — Count Valid K-Distance Strings**
Solve LeetCode Count Valid K-Distance Strings using Python and Tree & Graph. This solution finds the optimal result using Depth-First Search (DFS) / Breadth-First Search (BFS) in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count Valid K-Distance Strings |
| LeetCode | #4126 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | Depth-First Search (DFS) / Breadth-First Search (BFS) |
| Data Structure | Tree / Graph / Grid |
| Pattern | Tree & Graph |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given two integers `n` and `k`.

A string `s` of length `n` consisting of lowercase English letters is **valid** if `s[i]` and `s[i + k]` are **different** for every index `0 <= i < n - k`.

Return the **number** of valid strings of length `n`, **modulo** `10^9 + 7`.

## Constraints
- `2 <= n <= 10^5`
- `1 <= k < n`

## Examples
### Example 1
- **Input:** `n = 3, k = 1`
- **Output:** `16250`
- **Explanation:** At index 0, we can have 26 options, from `'a'` to `'z'`. 
 At index 1, we can have 25 options, from `'a'` to `'z'` except the character at index 0. 
 At index 2, we can have 25 options, from `'a'` to `'z'` except the character at index 1. 
 The total number of valid strings is `26 * 25 * 25 = 16250`.

### Example 2
- **Input:** `n = 3, k = 2`
- **Output:** `16900`
- **Explanation:** At index 0, we can have 26 options, from `'a'` to `'z'`. 
 At index 1, we can have 26 options, from `'a'` to `'z'`. 
 At index 2, we can have 25 options since it must be different from the character at index 0. 
 The total number of valid strings is `26 * 26 * 25 = 16900`.

## Key Insight
Leverage **Tree & Graph** with **Tree / Graph / Grid** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Count Valid K-Distance Strings**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 3, k = 1`.
2. **Processing Steps:** We apply **Depth-First Search (DFS) / Breadth-First Search (BFS)** using our **Tree / Graph / Grid**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `16250`.
4. **Verification:** At index 0, we can have 26 options, from `'a'` to `'z'`. 
 At index 1, we can have 25 options, from `'a'` to `'z'` except the character at index 0. 
 At index 2, we can have 25 options, from `'a'` to `'z'` except the character at index 1. 
 The total number of valid strings is `26 * 25 * 25 = 16250`.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(n) — Memory footprint corresponds to auxiliary storage for Tree / Graph / Grid.

## Pattern
**Tree & Graph**

## Topics
- Tree
- Graph
- DFS
- BFS

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        MOD = 10**9 + 7
        return pow(26, k, MOD) * pow(25, n - k, MOD) % MOD
```

## Why This Works
By utilizing **Tree & Graph**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [2857. Count Pairs of Points With Distance k](../../2501-3000/2857-count-pairs-of-points-with-distance-k/)
- [1111. Maximum Nesting Depth of Two Valid Parentheses Strings](../../1001-1500/1111-maximum-nesting-depth-of-two-valid-parentheses-strings/)
- [1359. Count All Valid Pickup and Delivery Options](../../1001-1500/1359-count-all-valid-pickup-and-delivery-options/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-valid-k-distance-strings/)
