# LeetCode 3909: Compare Sums of Bitonic Parts

**LeetCode Problem #3909 — Compare Sums of Bitonic Parts**
Solve LeetCode Compare Sums of Bitonic Parts using Python and Two Pointers. This solution finds the optimal result using Two Pointer Convergence & Scanning in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Compare Sums of Bitonic Parts |
| LeetCode | #3909 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | Two Pointer Convergence & Scanning |
| Data Structure | Array |
| Pattern | Two Pointers |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a **bitonic** array `nums` of length `n`.

Split the array into **two** parts:

**Ascending part**: from index 0 to the peak element (inclusive). 
 **Descending part**: from the peak element to index `n - 1` (inclusive).

The peak element belongs to both parts.

Return:

0 if the sum of the **ascending** part is greater. 
 1 if the sum of the **descending** part is greater. 
 -1 if both sums are **equal**.

**Notes**:

A **bitonic** array is an array that is **strictly increasing** up to a **single peak** element and then **strictly decreasing**. 
 An array is said to be **strictly increasing** if each element is **strictly greater** than its **previous** one (if exists). 
 An array is said to be **strictly decreasing** if each element is **strictly smaller** than its **previous** one (if exists).

## Constraints
- `3 <= n == nums.length <= 10^5`
- `1 <= nums[i] <= 10^9`
- `nums` is a bitonic array.

## Examples
### Example 1
- **Input:** `nums = [1,3,2,1]`
- **Output:** `1`
- **Explanation:** Peak element is `nums[1] = 3` 
 Ascending part = `[1, 3]`, sum is `1 + 3 = 4` 
 Descending part = `[3, 2, 1]`, sum is `3 + 2 + 1 = 6` 
 Since the descending part has a larger sum, return 1.

### Example 2
- **Input:** `nums = [2,4,5,2]`
- **Output:** `0`
- **Explanation:** Peak element is `nums[2] = 5` 
 Ascending part = `[2, 4, 5]`, sum is `2 + 4 + 5 = 11` 
 Descending part = `[5, 2]`, sum is `5 + 2 = 7` 
 Since the ascending part has a larger sum, return 0.

### Example 3
- **Input:** `nums = [1,2,4,3]`
- **Output:** `-1`
- **Explanation:** Peak element is `nums[2] = 4` 
 Ascending part = `[1, 2, 4]`, sum is `1 + 2 + 4 = 7` 
 Descending part = `[4, 3]`, sum is `4 + 3 = 7` 
 Since both parts have equal sums, return -1.

## Key Insight
Use two pointers moving toward each other or in parallel to process elements in a single pass without quadratic nested loops.

## Approach
To solve **Compare Sums of Bitonic Parts**, we observe the problem requirements and utilize the **Bit Manipulation** technique. We employ bitwise operations (`&`, `|`, `^`, `~`, `<<`, `>>`) to directly manipulate bits in constant time without allocating dynamic auxiliary structures.

## Algorithm
1. Apply bitwise masks or shift operators.
2. Accumulate bitwise state to determine final output.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,3,2,1]`.
2. **Processing Steps:** We apply **Two Pointer Convergence & Scanning** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `1`.
4. **Verification:** Peak element is `nums[1] = 3` 
 Ascending part = `[1, 3]`, sum is `1 + 3 = 4` 
 Descending part = `[3, 2, 1]`, sum is `3 + 2 + 1 = 6` 
 Since the descending part has a larger sum, return 1.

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
    def compareBitonicSums(self, nums) -> int:
        p = nums.index(max(nums))
        asc = sum(nums[:p + 1])
        desc = sum(nums[p:])
        if asc > desc:
            return 0
        if desc > asc:
            return 1
        return -1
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
- [165. Compare Version Numbers](../../0001-0500/0165-compare-version-numbers/)
- [844. Backspace String Compare](../../0501-1000/0844-backspace-string-compare/)
- [1170. Compare Strings by Frequency of the Smallest Character](../../1001-1500/1170-compare-strings-by-frequency-of-the-smallest-character/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/compare-sums-of-bitonic-parts/)
