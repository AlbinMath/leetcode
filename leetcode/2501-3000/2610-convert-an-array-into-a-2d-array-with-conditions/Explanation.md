# LeetCode 2610: Convert an Array Into a 2D Array With Conditions

**LeetCode Problem #2610 — Convert an Array Into a 2D Array With Conditions**
Solve LeetCode Convert an Array Into a 2D Array With Conditions using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Convert an Array Into a 2D Array With Conditions |
| LeetCode | #2610 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `nums`. You need to create a 2D array from `nums` satisfying the following conditions:

The 2D array should contain **only** the elements of the array `nums`. 
 Each row in the 2D array contains **distinct** integers. 
 The number of rows in the 2D array should be **minimal**.

Return *the resulting array*. If there are multiple answers, return any of them.

**Note** that the 2D array can have a different number of elements on each row.

## Constraints
- `1 <= nums.length <= 200`
- `1 <= nums[i] <= nums.length`

## Examples
### Example 1
- **Input:** `nums = [1,3,4,1,2,3,1]`
- **Output:** `[[1,3,4,2],[1,3],[1]]`
- **Explanation:** We can create a 2D array that contains the following rows:
- 1,3,4,2
- 1,3
- 1
All elements of nums were used, and each row of the 2D array contains distinct integers, so it is a valid answer.
It can be shown that we cannot have less than 3 rows in a valid array.

### Example 2
- **Input:** `nums = [1,2,3,4]`
- **Output:** `[[4,3,2,1]]`
- **Explanation:** All elements of the array are distinct, so we can keep all of them in the first row of the 2D array.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Convert an Array Into a 2D Array With Conditions**, we observe the problem requirements and utilize the **Array / General** technique. By maintaining a **Array**, we can store elements and their corresponding indices or frequencies. This allows us to look up complements or past values in $O(1)$ time instead of scanning through nested iterations.

## Algorithm
1. Initialize a **Array** to record observed values and indices.
2. Iterate through elements, querying the hash map for complementary conditions.
3. Insert the current element into the hash map if no match is found.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,3,4,1,2,3,1]`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `[[1,3,4,2],[1,3],[1]]`.
4. **Verification:** We can create a 2D array that contains the following rows:
- 1,3,4,2
- 1,3
- 1
All elements of nums were used, and each row of the 2D array contains distinct integers, so it is a valid answer.
It can be shown that we cannot have less than 3 rows in a valid array.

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
from typing import List
from collections import defaultdict

class Solution:
    def findMatrix(self, nums: List[int]) -> List[List[int]]:
        seen = defaultdict(int)
        res = []
        for x in nums:
            r = seen[x]
            if r == len(res):
                res.append([])
            res[r].append(x)
            seen[x] += 1
        return res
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
- [2022. Convert 1D Array Into 2D Array](../../2001-2500/2022-convert-1d-array-into-2d-array/)
- [108. Convert Sorted Array to Binary Search Tree](../../0001-0500/0108-convert-sorted-array-to-binary-search-tree/)
- [659. Split Array into Consecutive Subsequences](../../0501-1000/0659-split-array-into-consecutive-subsequences/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/convert-an-array-into-a-2d-array-with-conditions/)
