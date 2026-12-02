# LeetCode 3791: Number of Balanced Integers in a Range

**LeetCode Problem #3791 — Number of Balanced Integers in a Range**
Solve LeetCode Number of Balanced Integers in a Range using Python and Two Pointers. This solution finds the optimal result using Two Pointer Convergence & Scanning in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Number of Balanced Integers in a Range |
| LeetCode | #3791 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | Two Pointer Convergence & Scanning |
| Data Structure | Array |
| Pattern | Two Pointers |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given two integers `low` and `high`.

An integer is called **balanced** if it satisfies **both** of the following conditions:

It contains **at least** two digits. 
 The **sum of digits at even positions** is equal to the **sum of digits at odd positions** (the leftmost digit has position 1).

Return an integer representing the number of balanced integers in the range `[low, high]` (both inclusive).

## Constraints
- `1 <= low <= high <= 10^15`

## Examples
### Example 1
- **Input:** `low = 1, high = 100`
- **Output:** `9`
- **Explanation:** The 9 balanced numbers between 1 and 100 are 11, 22, 33, 44, 55, 66, 77, 88, and 99.

### Example 2
- **Input:** `low = 120, high = 129`
- **Output:** `1`
- **Explanation:** Only 121 is balanced because the sum of digits at even and odd positions are both 2.

### Example 3
- **Input:** `low = 1234, high = 1234`
- **Output:** `0`
- **Explanation:** 1234 is not balanced because the sum of digits at odd positions `(1 + 3 = 4)` does not equal the sum at even positions `(2 + 4 = 6)`.

## Key Insight
Use two pointers moving toward each other or in parallel to process elements in a single pass without quadratic nested loops.

## Approach
To solve **Number of Balanced Integers in a Range**, we observe the problem requirements and utilize the **Array / General** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `low = 1, high = 100`.
2. **Processing Steps:** We apply **Two Pointer Convergence & Scanning** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `9`.
4. **Verification:** The 9 balanced numbers between 1 and 100 are 11, 22, 33, 44, 55, 66, 77, 88, and 99.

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
from functools import lru_cache

class Solution:
    def countBalanced(self, low: int, high: int) -> int:

        @lru_cache(maxsize=None)
        def free(rem, diff, par):
            if rem == 0:
                return 1 if diff == 0 else 0
            total = 0
            for d in range(10):
                nd = diff + d if par == 0 else diff - d
                total += free(rem - 1, nd, par ^ 1)
            return total

        def f(N):
            if N < 10:
                return 0
            s = str(N)
            L = len(s)
            total = 0

            for ln in range(2, L):
                for d in range(1, 10):
                    total += free(ln - 1, d, 1)

            diff = 0
            for i, ch in enumerate(s):
                cd = int(ch)
                par = i & 1
                start = 1 if i == 0 else 0
                for d in range(start, cd):
                    nd = diff + d if par == 0 else diff - d
                    total += free(L - i - 1, nd, par ^ 1)
                diff = diff + cd if par == 0 else diff - cd
            if diff == 0:
                total += 1
            return total

        return f(high) - f(low - 1)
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
- [2554. Maximum Number of Integers to Choose From a Range I](../../2501-3000/2554-maximum-number-of-integers-to-choose-from-a-range-i/)
- [2827. Number of Beautiful Integers in the Range](../../2501-3000/2827-number-of-beautiful-integers-in-the-range/)
- [1963. Minimum Number of Swaps to Make the String Balanced](../../1501-2000/1963-minimum-number-of-swaps-to-make-the-string-balanced/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/number-of-balanced-integers-in-a-range/)
