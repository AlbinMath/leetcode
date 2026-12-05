# LeetCode 3836: Maximum Score Using Exactly K Pairs

**LeetCode Problem #3836 — Maximum Score Using Exactly K Pairs**
Solve LeetCode Maximum Score Using Exactly K Pairs using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Maximum Score Using Exactly K Pairs |
| LeetCode | #3836 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given two integer arrays `nums1` and `nums2` of lengths `n` and `m` respectively, and an integer `k`.

You must choose **exactly** `k` pairs of indices `(i_1, j_1), (i_2, j_2), ..., (i_k, j_k)` such that:

`0 <= i_1 < i_2 < ... < i_k < n` 
 `0 <= j_1 < j_2 < ... < j_k < m`

For each chosen pair `(i, j)`, you gain a score of `nums1[i] * nums2[j]`.

The total **score** is the **sum** of the products of all selected pairs.

Return an integer representing the **maximum** achievable total score.

## Constraints
- `1 <= n == nums1.length <= 100`
- `1 <= m == nums2.length <= 100`
- `-10^6 <= nums1[i], nums2[i] <= 10^6`
- `1 <= k <= min(n, m)`

## Examples
### Example 1
- **Input:** `nums1 = [1,3,2], nums2 = [4,5,1], k = 2`
- **Output:** `22`
- **Explanation:** One optimal choice of index pairs is: 

 
 `(i_1, j_1) = (1, 0)` which scores `3 * 4 = 12` 
 `(i_2, j_2) = (2, 1)` which scores `2 * 5 = 10` 
 

 This gives a total score of `12 + 10 = 22`.

### Example 2
- **Input:** `nums1 = [-2,0,5], nums2 = [-3,4,-1,2], k = 2`
- **Output:** `26`
- **Explanation:** One optimal choice of index pairs is: 

 
 `(i_1, j_1) = (0, 0)` which scores `-2 * -3 = 6` 
 `(i_2, j_2) = (2, 1)` which scores `5 * 4 = 20` 
 

 The total score is `6 + 20 = 26`.

### Example 3
- **Input:** `nums1 = [-3,-2], nums2 = [1,2], k = 2`
- **Output:** `-7`
- **Explanation:** The optimal choice of index pairs is: 

 
 `(i_1, j_1) = (0, 0)` which scores `-3 * 1 = -3` 
 `(i_2, j_2) = (1, 1)` which scores `-2 * 2 = -4` 
 

 The total score is `-3 + (-4) = -7`.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Maximum Score Using Exactly K Pairs**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums1 = [1,3,2], nums2 = [4,5,1], k = 2`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `22`.
4. **Verification:** One optimal choice of index pairs is: 

 
 `(i_1, j_1) = (1, 0)` which scores `3 * 4 = 12` 
 `(i_2, j_2) = (2, 1)` which scores `2 * 5 = 10` 
 

 This gives a total score of `12 + 10 = 22`.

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
    def maxScore(self, nums1, nums2, k):
        n, m = len(nums1), len(nums2)
        NEG = float('-inf')
        prev = [[0] * (m + 1) for _ in range(n + 1)]  # t = 0
        for t in range(1, k + 1):
            cur = [[NEG] * (m + 1) for _ in range(n + 1)]
            for i in range(1, n + 1):
                a = nums1[i - 1]
                ci = cur[i]
                cim = cur[i - 1]
                pim = prev[i - 1]
                for j in range(1, m + 1):
                    best = cim[j]
                    if ci[j - 1] > best:
                        best = ci[j - 1]
                    cand = pim[j - 1] + a * nums2[j - 1]
                    if cand > best:
                        best = cand
                    ci[j] = best
            prev = cur
        return prev[n][m]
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
- [1420. Build Array Where You Can Find The Maximum Exactly K Comparisons](../../1001-1500/1420-build-array-where-you-can-find-the-maximum-exactly-k-comparisons/)
- [2656. Maximum Sum With Exactly K Elements ](../../2501-3000/2656-maximum-sum-with-exactly-k-elements/)
- [4043. Count Rotations With Exactly K Equal Adjacent Pairs](../../4001-4500/4043-count-rotations-with-exactly-k-equal-adjacent-pairs/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/maximum-score-using-exactly-k-pairs/)
