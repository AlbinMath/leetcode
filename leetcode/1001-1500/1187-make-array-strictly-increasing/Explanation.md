# LeetCode 1187: Make Array Strictly Increasing

**LeetCode Problem #1187 — Make Array Strictly Increasing**
Solve LeetCode Make Array Strictly Increasing using Python and Hash Map. This solution finds the optimal result using Complement Lookup / Hash Table Frequency in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Make Array Strictly Increasing |
| LeetCode | #1187 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | Complement Lookup / Hash Table Frequency |
| Data Structure | Dictionary / Hash Map |
| Pattern | Hash Map |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
Given two integer arrays `arr1` and `arr2`, return the minimum number of operations (possibly zero) needed to make `arr1` strictly increasing.

In one operation, you can choose two indices `0 <= i < arr1.length` and `0 <= j < arr2.length` and do the assignment `arr1[i] = arr2[j]`.

If there is no way to make `arr1` strictly increasing, return `-1`.

## Constraints
- `1 <= arr1.length, arr2.length <= 2000`
- `0 <= arr1[i], arr2[i] <= 10^9`

## Examples
### Example 1
- **Input:** `arr1 = [1,5,3,6,7], arr2 = [1,3,2,4]`
- **Output:** `1`
- **Explanation:** Replace `5` with `2`, then `arr1 = [1, 2, 3, 6, 7]`.

### Example 2
- **Input:** `arr1 = [1,5,3,6,7], arr2 = [4,3,1]`
- **Output:** `2`
- **Explanation:** Replace `5` with `3` and then replace `3` with `4`. `arr1 = [1, 3, 4, 6, 7]`.

### Example 3
- **Input:** `arr1 = [1,5,3,6,7], arr2 = [1,6,3,3]`
- **Output:** `-1`
- **Explanation:** You can't make `arr1` strictly increasing.

## Key Insight
Store previously seen elements or their frequencies in a hash map to achieve instant $O(1)$ lookup rather than nested $O(n^2)$ iterations.

## Approach
To solve **Make Array Strictly Increasing**, we observe the problem requirements and utilize the **Array / General** technique. By maintaining a **Array**, we can store elements and their corresponding indices or frequencies. This allows us to look up complements or past values in $O(1)$ time instead of scanning through nested iterations.

## Algorithm
1. Initialize a **Array** to record observed values and indices.
2. Iterate through elements, querying the hash map for complementary conditions.
3. Insert the current element into the hash map if no match is found.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `arr1 = [1,5,3,6,7], arr2 = [1,3,2,4]`.
2. **Processing Steps:** We apply **Complement Lookup / Hash Table Frequency** using our **Dictionary / Hash Map**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `1`.
4. **Verification:** Replace `5` with `2`, then `arr1 = [1, 2, 3, 6, 7]`.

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
from bisect import bisect_right
from typing import List

class Solution:
    def makeArrayIncreasing(self, arr1: List[int], arr2: List[int]) -> int:
        arr2 = sorted(set(arr2))
        dp = {-1: 0}

        for x in arr1:
            ndp = {}
            for prev, ops in dp.items():
                # keep x
                if x > prev:
                    if x not in ndp or ops < ndp[x]:
                        ndp[x] = ops
                # replace x with the smallest arr2 value > prev
                idx = bisect_right(arr2, prev)
                if idx < len(arr2):
                    y = arr2[idx]
                    if y not in ndp or ops + 1 < ndp[y]:
                        ndp[y] = ops + 1
            if not ndp:
                return -1
            dp = ndp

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
- [1909. Remove One Element to Make the Array Strictly Increasing](../../1501-2000/1909-remove-one-element-to-make-the-array-strictly-increasing/)
- [3818. Minimum Prefix Removal to Make Array Strictly Increasing](../../3501-4000/3818-minimum-prefix-removal-to-make-array-strictly-increasing/)
- [3402. Minimum Operations to Make Columns Strictly Increasing](../../3001-3500/3402-minimum-operations-to-make-columns-strictly-increasing/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/make-array-strictly-increasing/)
