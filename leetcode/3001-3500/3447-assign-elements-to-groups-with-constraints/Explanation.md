# LeetCode 3447: Assign Elements to Groups with Constraints

**LeetCode Problem #3447 — Assign Elements to Groups with Constraints**
Solve LeetCode Assign Elements to Groups with Constraints using Python and Two Pointers. This solution finds the optimal result using Two Pointer Convergence & Scanning in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Assign Elements to Groups with Constraints |
| LeetCode | #3447 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | Two Pointer Convergence & Scanning |
| Data Structure | Array |
| Pattern | Two Pointers |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `groups`, where `groups[i]` represents the size of the `i^th` group. You are also given an integer array `elements`.

Your task is to assign **one** element to each group based on the following rules:

An element at index `j` can be assigned to a group `i` if `groups[i]` is **divisible** by `elements[j]`. 
 If there are multiple elements that can be assigned, assign the element with the **smallest index** `j`. 
 If no element satisfies the condition for a group, assign -1 to that group.

Return an integer array `assigned`, where `assigned[i]` is the index of the element chosen for group `i`, or -1 if no suitable element exists.

**Note**: An element may be assigned to more than one group.

## Constraints
- `1 <= groups.length <= 10^5`
- `1 <= elements.length <= 10^5`
- `1 <= groups[i] <= 10^5`
- `1 <= elements[i] <= 10^5`

## Examples
### Example 1
- **Input:** `groups = [8,4,3,2,4], elements = [4,2]`
- **Output:** `[0,0,-1,1,0]`
- **Explanation:** `elements[0] = 4` is assigned to groups 0, 1, and 4. 
 `elements[1] = 2` is assigned to group 3. 
 Group 2 cannot be assigned any element.

### Example 2
- **Input:** `groups = [2,3,5,7], elements = [5,3,3]`
- **Output:** `[-1,1,0,-1]`
- **Explanation:** `elements[1] = 3` is assigned to group 1. 
 `elements[0] = 5` is assigned to group 2. 
 Groups 0 and 3 cannot be assigned any element.

### Example 3
- **Input:** `groups = [10,21,30,41], elements = [2,1]`
- **Output:** `[0,1,0,1]`
- **Explanation:** `elements[0] = 2` is assigned to the groups with even values, and `elements[1] = 1` is assigned to the groups with odd values.

## Key Insight
Use two pointers moving toward each other or in parallel to process elements in a single pass without quadratic nested loops.

## Approach
To solve **Assign Elements to Groups with Constraints**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `groups = [8,4,3,2,4], elements = [4,2]`.
2. **Processing Steps:** We apply **Two Pointer Convergence & Scanning** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `[0,0,-1,1,0]`.
4. **Verification:** `elements[0] = 4` is assigned to groups 0, 1, and 4. 
 `elements[1] = 2` is assigned to group 3. 
 Group 2 cannot be assigned any element.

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
    def assignElements(self, groups: List[int], elements: List[int]) -> List[int]:
        M = max(groups)
        best = [-1] * (M + 1)
        seen = set()
        for j, e in enumerate(elements):
            if e in seen or e > M:
                continue
            seen.add(e)
            for m in range(e, M + 1, e):
                if best[m] == -1:
                    best[m] = j
        return [best[g] for g in groups]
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
- [3380. Maximum Area Rectangle With Point Constraints I](../../3001-3500/3380-maximum-area-rectangle-with-point-constraints-i/)
- [3382. Maximum Area Rectangle With Point Constraints II](../../3001-3500/3382-maximum-area-rectangle-with-point-constraints-ii/)
- [203. Remove Linked List Elements](../../0001-0500/0203-remove-linked-list-elements/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/assign-elements-to-groups-with-constraints/)
