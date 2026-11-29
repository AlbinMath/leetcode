# LeetCode 2569: Handling Sum Queries After Update

**LeetCode Problem #2569 — Handling Sum Queries After Update**
Solve LeetCode Handling Sum Queries After Update using Python and Two Pointers. This solution finds the optimal result using Two Pointer Convergence & Scanning in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Handling Sum Queries After Update |
| LeetCode | #2569 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | Two Pointer Convergence & Scanning |
| Data Structure | Array |
| Pattern | Two Pointers |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given two **0-indexed** arrays `nums1` and `nums2` and a 2D array `queries` of queries. There are three types of queries:

For a query of type 1, `queries[i] = [1, l, r]`. Flip the values from `0` to `1` and from `1` to `0` in `nums1` from index `l` to index `r`. Both `l` and `r` are **0-indexed**. 
 For a query of type 2, `queries[i] = [2, p, 0]`. For every index `0 <= i < n`, set `nums2[i] = nums2[i] + nums1[i] * p`. 
 For a query of type 3, `queries[i] = [3, 0, 0]`. Find the sum of the elements in `nums2`.

Return *an array containing all the answers to the third type queries.*

## Constraints
- `1 <= nums1.length,nums2.length <= 10^5`
- `nums1.length = nums2.length`
- `1 <= queries.length <= 10^5`
- ` queries[i].length = 3 `
- ` 0 <= l <= r <= nums1.length - 1 `
- ` 0 <= p <= 10^6 `
- `0 <= nums1[i] <= 1`
- `0 <= nums2[i] <= 10^9`

## Examples
### Example 1
- **Input:** `nums1 = [1,0,1], nums2 = [0,0,0], queries = [[1,1,1],[2,1,0],[3,0,0]]`
- **Output:** `[3]`
- **Explanation:** After the first query nums1 becomes [1,1,1]. After the second query, nums2 becomes [1,1,1], so the answer to the third query is 3. Thus, [3] is returned.

### Example 2
- **Input:** `nums1 = [1], nums2 = [5], queries = [[2,0,0],[3,0,0]]`
- **Output:** `[5]`
- **Explanation:** After the first query, nums2 remains [5], so the answer to the second query is 5. Thus, [5] is returned.

## Key Insight
Use two pointers moving toward each other or in parallel to process elements in a single pass without quadratic nested loops.

## Approach
To solve **Handling Sum Queries After Update**, we observe the problem requirements and utilize the **Array / General** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums1 = [1,0,1], nums2 = [0,0,0], queries = [[1,1,1],[2,1,0],[3,0,0]]`.
2. **Processing Steps:** We apply **Two Pointer Convergence & Scanning** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `[3]`.
4. **Verification:** After the first query nums1 becomes [1,1,1]. After the second query, nums2 becomes [1,1,1], so the answer to the third query is 3. Thus, [3] is returned.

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
    def handleQuery(self, nums1: List[int], nums2: List[int], queries: List[List[int]]) -> List[int]:
        n = len(nums1)
        size = 1
        while size < n:
            size *= 2

        cnt = [0] * (2 * size)
        length = [0] * (2 * size)
        lazy = [False] * (2 * size)

        for i in range(n):
            cnt[size + i] = nums1[i]
            length[size + i] = 1
        for i in range(size - 1, 0, -1):
            cnt[i] = cnt[2 * i] + cnt[2 * i + 1]
            length[i] = length[2 * i] + length[2 * i + 1]

        def apply(node):
            cnt[node] = length[node] - cnt[node]
            lazy[node] = not lazy[node]

        def push(node):
            if lazy[node]:
                apply(2 * node)
                apply(2 * node + 1)
                lazy[node] = False

        def update(node, nl, nr, l, r):
            if r < nl or nr < l or length[node] == 0:
                return
            if l <= nl and nr <= r:
                apply(node)
                return
            push(node)
            mid = (nl + nr) // 2
            update(2 * node, nl, mid, l, r)
            update(2 * node + 1, mid + 1, nr, l, r)
            cnt[node] = cnt[2 * node] + cnt[2 * node + 1]

        total = sum(nums2)
        res = []
        for t, a, b in queries:
            if t == 1:
                update(1, 0, size - 1, a, b)
            elif t == 2:
                total += a * cnt[1]
            else:
                res.append(total)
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
- [985. Sum of Even Numbers After Queries](../../0501-1000/0985-sum-of-even-numbers-after-queries/)
- [2718. Sum of Matrix After Queries](../../2501-3000/2718-sum-of-matrix-after-queries/)
- [2458. Height of Binary Tree After Subtree Removal Queries](../../2001-2500/2458-height-of-binary-tree-after-subtree-removal-queries/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/handling-sum-queries-after-update/)
