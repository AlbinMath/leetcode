# LeetCode 2155: All Divisions With the Highest Score of a Binary Array

**LeetCode Problem #2155 — All Divisions With the Highest Score of a Binary Array**
Solve LeetCode All Divisions With the Highest Score of a Binary Array using Python and Binary Search. This solution finds the optimal result using Modified Binary Search in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | All Divisions With the Highest Score of a Binary Array |
| LeetCode | #2155 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | Modified Binary Search |
| Data Structure | Sorted Array |
| Pattern | Binary Search |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a **0-indexed** binary array `nums` of length `n`. `nums` can be divided at index `i` (where `0 <= i <= n)` into two arrays (possibly empty) `nums_left` and `nums_right`:

`nums_left` has all the elements of `nums` between index `0` and `i - 1` **(inclusive)**, while `nums_right` has all the elements of nums between index `i` and `n - 1` **(inclusive)**. 
 If `i == 0`, `nums_left` is **empty**, while `nums_right` has all the elements of `nums`. 
 If `i == n`, `nums_left` has all the elements of nums, while `nums_right` is **empty**.

The **division score** of an index `i` is the **sum** of the number of `0`'s in `nums_left` and the number of `1`'s in `nums_right`.

Return ***all distinct indices** that have the **highest** possible **division score***. You may return the answer in **any order**.

## Constraints
- `n == nums.length`
- `1 <= n <= 10^5`
- `nums[i]` is either `0` or `1`.

## Examples
### Example 1
- **Input:** `nums = [0,0,1,0]`
- **Output:** `[2,4]`
- **Explanation:** Division at index
- 0: nums_left is []. nums_right is [0,0,

### Example 2
- **Input:** `nums = [0,0,0]`
- **Output:** `[3]`
- **Explanation:** Division at index
- 0: nums_left is []. nums_right is [0,0,0]. The score is 0 + 0 = 0.
- 1: nums_left is [

### Example 3
- **Input:** `nums = [1,1]`
- **Output:** `[0]`
- **Explanation:** Division at index
- 0: nums_left is []. nums_right is [

## Key Insight
Exploit sorted ordering or monotonic properties to eliminate half of the search space at each step in $O(\log n)$ time.

## Approach
To solve **All Divisions With the Highest Score of a Binary Array**, we observe the problem requirements and utilize the **Bit Manipulation** technique. We employ bitwise operations (`&`, `|`, `^`, `~`, `<<`, `>>`) to directly manipulate bits in constant time without allocating dynamic auxiliary structures.

## Algorithm
1. Apply bitwise masks or shift operators.
2. Accumulate bitwise state to determine final output.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [0,0,1,0]`.
2. **Processing Steps:** We apply **Modified Binary Search** using our **Sorted Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `[2,4]`.
4. **Verification:** Division at index
- 0: nums_left is []. nums_right is [0,0,

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Sorted Array.

## Pattern
**Binary Search**

## Topics
- Binary Search
- Divide and Conquer
- Search Space

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
from typing import List

class Solution:
    def maxScoreIndices(self, nums: List[int]) -> List[int]:
        score = sum(nums)
        best = score
        res = [0]
        for i, x in enumerate(nums):
            score += 1 if x == 0 else -1
            if score > best:
                best = score
                res = [i + 1]
            elif score == best:
                res.append(i + 1)
        return res
```

## Why This Works
By utilizing **Binary Search**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Applying standard binary search without accounting for array rotation or duplicates.
2. Off-by-one errors when updating boundary pointers (`left = mid + 1` vs `right = mid - 1`).
3. Integer overflow during midpoint calculation (use `mid = left + (right - left) // 2`).

## Interview Notes
- **Tests:** Logarithmic search space reduction, boundary handling, and invariant preservation.
- **Follow-up:** How does performance change if the array contains duplicate elements?

## Related Problems
- [2593. Find Score of an Array After Marking All Elements](../../2501-3000/2593-find-score-of-an-array-after-marking-all-elements/)
- [2640. Find the Score of All Prefixes of an Array](../../2501-3000/2640-find-the-score-of-all-prefixes-of-an-array/)
- [108. Convert Sorted Array to Binary Search Tree](../../0001-0500/0108-convert-sorted-array-to-binary-search-tree/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/all-divisions-with-the-highest-score-of-a-binary-array/)
