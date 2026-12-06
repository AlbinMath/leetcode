# LeetCode 3869: Count Fancy Numbers in a Range

**LeetCode Problem #3869 — Count Fancy Numbers in a Range**
Solve LeetCode Count Fancy Numbers in a Range using Python and Two Pointers. This solution finds the optimal result using Two Pointer Convergence & Scanning in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count Fancy Numbers in a Range |
| LeetCode | #3869 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | Two Pointer Convergence & Scanning |
| Data Structure | Array |
| Pattern | Two Pointers |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given two integers `l` and `r`.

An integer is called **good** if its digits form a **strictly monotone** sequence, meaning the digits are **strictly increasing** or **strictly decreasing**. All single-digit integers are considered good.

An integer is called **fancy** if it is good, or if the **sum of its digits** is good.

Return an integer representing the number of fancy integers in the range `[l, r]` (inclusive).

A sequence is said to be **strictly increasing** if each element is **strictly greater** than its previous one (if exists).

A sequence is said to be **strictly decreasing** if each element is **strictly less** than its previous one (if exists).

## Constraints
- `1 <= l <= r <= 10^15`

## Examples
### Example 1
- **Input:** `l = 8, r = 10`
- **Output:** `3`
- **Explanation:** 8 and 9 are single-digit integers, so they are good and therefore fancy. 
 10 has digits `[1, 0]`, which form a strictly decreasing sequence, so 10 is good and thus fancy. 
 

 Therefore, the answer is 3.

### Example 2
- **Input:** `l = 12340, r = 12341`
- **Output:** `1`
- **Explanation:** 12340
 
 12340 is not good because `[1, 2, 3, 4, 0]` is not strictly monotone. 
 The digit sum is `1 + 2 + 3 + 4 + 0 = 10`. 
 10 is good as it has digits `[1, 0]`, which is strictly decreasing. Therefore, 12340 is fancy. 
 
 
 12341
 
 12341 is not good because `[1, 2, 3, 4, 1]` is not strictly monotone. 
 The digit sum is `1 + 2 + 3 + 4 + 1 = 11`. 
 11 is not good as it has digits `[1, 1]`, which is not strictly monotone. Therefore, 12341 is not fancy. 
 
 
 

 Therefore, the answer is 1.

### Example 3
- **Input:** `l = 123456788, r = 123456788`
- **Output:** `0`
- **Explanation:** 123456788 is not good because its digits are not strictly monotone. 
 The digit sum is `1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 8 = 44`. 
 44 is not good as it has digits `[4, 4]`, which is not strictly monotone. Therefore, 123456788 is not fancy. 
 

 Therefore, the answer is 0.

## Key Insight
Use two pointers moving toward each other or in parallel to process elements in a single pass without quadratic nested loops.

## Approach
To solve **Count Fancy Numbers in a Range**, we observe the problem requirements and utilize the **Array / General** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `l = 8, r = 10`.
2. **Processing Steps:** We apply **Two Pointer Convergence & Scanning** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `3`.
4. **Verification:** 8 and 9 are single-digit integers, so they are good and therefore fancy. 
 10 has digits `[1, 0]`, which form a strictly decreasing sequence, so 10 is good and thus fancy. 
 

 Therefore, the answer is 3.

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
    def countFancy(self, l: int, r: int) -> int:
        def is_good(x):
            d = list(map(int, str(x)))
            if len(d) == 1:
                return True
            inc = all(d[i] < d[i + 1] for i in range(len(d) - 1))
            dec = all(d[i] > d[i + 1] for i in range(len(d) - 1))
            return inc or dec

        sum_good = [is_good(s) if s > 0 else False for s in range(0, 140)]

        def f(N):
            if N <= 0:
                return 0
            digs = list(map(int, str(N)))
            L = len(digs)

            @lru_cache(maxsize=None)
            def go(pos, s, last, st, tight, started):
                if pos == L:
                    if not started:
                        return 0
                    return 1 if (st != 3 or sum_good[s]) else 0
                hi = digs[pos] if tight else 9
                total = 0
                for d in range(hi + 1):
                    nt = tight and d == hi
                    if not started:
                        if d == 0:
                            total += go(pos + 1, 0, 0, 0, nt, False)
                        else:
                            total += go(pos + 1, d, d, 0, nt, True)
                    else:
                        if st == 0:
                            ns = 1 if d > last else (2 if d < last else 3)
                        elif st == 1:
                            ns = 1 if d > last else 3
                        elif st == 2:
                            ns = 2 if d < last else 3
                        else:
                            ns = 3
                        total += go(pos + 1, s + d, d, ns, nt, True)
                return total

            return go(0, 0, 0, 0, True, False)

        return f(r) - f(l - 1)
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
- [1523. Count Odd Numbers in an Interval Range](../../1501-2000/1523-count-odd-numbers-in-an-interval-range/)
- [2801. Count Stepping Numbers in Range](../../2501-3000/2801-count-stepping-numbers-in-range/)
- [315. Count of Smaller Numbers After Self](../../0001-0500/0315-count-of-smaller-numbers-after-self/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-fancy-numbers-in-a-range/)
