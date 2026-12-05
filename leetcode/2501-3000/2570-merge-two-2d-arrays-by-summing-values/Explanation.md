# LeetCode 2570: Merge Two 2D Arrays by Summing Values

**LeetCode Problem #2570 — Merge Two 2D Arrays by Summing Values**
Solve LeetCode Merge Two 2D Arrays by Summing Values using Python and Two Pointers. This solution finds the optimal result using Two Pointer Convergence & Scanning in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Merge Two 2D Arrays by Summing Values |
| LeetCode | #2570 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | Two Pointer Convergence & Scanning |
| Data Structure | Array |
| Pattern | Two Pointers |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given two **2D** integer arrays `nums1` and `nums2.`

`nums1[i] = [id_i, val_i]` indicate that the number with the id `id_i` has a value equal to `val_i`. 
 `nums2[i] = [id_i, val_i]` indicate that the number with the id `id_i` has a value equal to `val_i`.

Each array contains **unique** ids and is sorted in **ascending** order by id.

Merge the two arrays into one array that is sorted in ascending order by id, respecting the following conditions:

Only ids that appear in at least one of the two arrays should be included in the resulting array. 
 Each id should be included **only once** and its value should be the sum of the values of this id in the two arrays. If the id does not exist in one of the two arrays, then assume its value in that array to be `0`.

Return *the resulting array*. The returned array must be sorted in ascending order by id.

## Constraints
- `1 <= nums1.length, nums2.length <= 200`
- `nums1[i].length == nums2[j].length == 2`
- `1 <= id_i, val_i <= 1000`
- Both arrays contain unique ids.
- Both arrays are in strictly ascending order by id.

## Examples
### Example 1
- **Input:** `nums1 = [[1,2],[2,3],[4,5]], nums2 = [[1,4],[3,2],[4,1]]`
- **Output:** `[[1,6],[2,3],[3,2],[4,6]]`
- **Explanation:** The resulting array contains the following:
- id = 1, the value of this id is 2 + 4 = 6.
- id = 2, the value of this id is 3.
- id = 3, the value of this id is 2.
- id = 4, the value of this id is 5 + 1 = 6.

### Example 2
- **Input:** `nums1 = [[2,4],[3,6],[5,5]], nums2 = [[1,3],[4,3]]`
- **Output:** `[[1,3],[2,4],[3,6],[4,3],[5,5]]`
- **Explanation:** There are no common ids, so we just include each id with its value in the resulting list.

## Key Insight
Use two pointers moving toward each other or in parallel to process elements in a single pass without quadratic nested loops.

## Approach
To solve **Merge Two 2D Arrays by Summing Values**, we observe the problem requirements and utilize the **Array / General** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums1 = [[1,2],[2,3],[4,5]], nums2 = [[1,4],[3,2],[4,1]]`.
2. **Processing Steps:** We apply **Two Pointer Convergence & Scanning** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `[[1,6],[2,3],[3,2],[4,6]]`.
4. **Verification:** The resulting array contains the following:
- id = 1, the value of this id is 2 + 4 = 6.
- id = 2, the value of this id is 3.
- id = 3, the value of this id is 2.
- id = 4, the value of this id is 5 + 1 = 6.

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
from typing import List

class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        i = j = 0
        n, m = len(nums1), len(nums2)
        res = []
        while i < n and j < m:
            id1, v1 = nums1[i]
            id2, v2 = nums2[j]
            if id1 == id2:
                res.append([id1, v1 + v2])
                i += 1
                j += 1
            elif id1 < id2:
                res.append([id1, v1])
                i += 1
            else:
                res.append([id2, v2])
                j += 1
        res.extend(nums1[i:])
        res.extend(nums2[j:])
        return res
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
- [2154. Keep Multiplying Found Values by Two](../../2001-2500/2154-keep-multiplying-found-values-by-two/)
- [3880. Minimum Absolute Difference Between Two Values](../../3501-4000/3880-minimum-absolute-difference-between-two-values/)
- [4. Median of Two Sorted Arrays](../../0001-0500/0004-median-of-two-sorted-arrays/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/merge-two-2d-arrays-by-summing-values/)
