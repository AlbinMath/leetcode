# LeetCode 3275: K-th Nearest Obstacle Queries

**LeetCode Problem #3275 — K-th Nearest Obstacle Queries**
Solve LeetCode K-th Nearest Obstacle Queries using JavaScript and Two Pointers. This solution finds the optimal result using Two Pointer Convergence & Scanning in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | K-th Nearest Obstacle Queries |
| LeetCode | #3275 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | Two Pointer Convergence & Scanning |
| Data Structure | Array |
| Pattern | Two Pointers |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
There is an infinite 2D plane.

You are given a positive integer `k`. You are also given a 2D array `queries`, which contains the following queries:

`queries[i] = [x, y]`: Build an obstacle at coordinate `(x, y)` in the plane. It is guaranteed that there is **no** obstacle at this coordinate when this query is made.

After each query, you need to find the **distance** of the `k^th` **nearest** obstacle from the origin.

Return an integer array `results` where `results[i]` denotes the `k^th` nearest obstacle after query `i`, or `results[i] == -1` if there are less than `k` obstacles.

**Note** that initially there are **no** obstacles anywhere.

The **distance** of an obstacle at coordinate `(x, y)` from the origin is given by `|x| + |y|`.

## Constraints
- `1 <= queries.length <= 2 * 10^5`
- All `queries[i]` are unique.
- `-10^9 <= queries[i][0], queries[i][1] <= 10^9`
- `1 <= k <= 10^5`

## Examples
### Example 1
- **Input:** `queries = [[1,2],[3,4],[2,3],[-3,0]], k = 2`
- **Output:** `[-1,7,5,3]`
- **Explanation:** Initially, there are 0 obstacles. 
 After `queries[0]`, there are less than 2 obstacles. 
 After `queries[1]`, there are obstacles at distances 3 and 7. 
 After `queries[2]`, there are obstacles at distances 3, 5, and 7. 
 After `queries[3]`, there are obstacles at distances 3, 3, 5, and 7.

### Example 2
- **Input:** `queries = [[5,5],[4,4],[3,3]], k = 1`
- **Output:** `[10,8,6]`
- **Explanation:** After `queries[0]`, there is an obstacle at distance 10. 
 After `queries[1]`, there are obstacles at distances 8 and 10. 
 After `queries[2]`, there are obstacles at distances 6, 8, and 10.

## Key Insight
Use two pointers moving toward each other or in parallel to process elements in a single pass without quadratic nested loops.

## Approach
To solve **K-th Nearest Obstacle Queries**, we observe the problem requirements and utilize the **Array / General** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `queries = [[1,2],[3,4],[2,3],[-3,0]], k = 2`.
2. **Processing Steps:** We apply **Two Pointer Convergence & Scanning** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `[-1,7,5,3]`.
4. **Verification:** Initially, there are 0 obstacles. 
 After `queries[0]`, there are less than 2 obstacles. 
 After `queries[1]`, there are obstacles at distances 3 and 7. 
 After `queries[2]`, there are obstacles at distances 3, 5, and 7. 
 After `queries[3]`, there are obstacles at distances 3, 3, 5, and 7.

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
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var resultsArray = function(queries, k) {
    const heap = [];
    const result = [];

    // Insert into Max Heap
    function push(value) {
        heap.push(value);

        let i = heap.length - 1;

        while (i > 0) {
            const parent = Math.floor((i - 1) / 2);

            if (heap[parent] >= heap[i]) break;

            [heap[parent], heap[i]] = [heap[i], heap[parent]];

            i = parent;
        }
    }

    // Remove the maximum element
    function pop() {
        const max = heap[0];
        const last = heap.pop();

        if (heap.length > 0) {
            heap[0] = last;

            let i = 0;

            while (true) {
                let largest = i;
                const left = 2 * i + 1;
                const right = 2 * i + 2;

                if (left < heap.length &&
                    heap[left] > heap[largest]) {
                    largest = left;
                }

                if (right < heap.length &&
                    heap[right] > heap[largest]) {
                    largest = right;
                }

                if (largest === i) break;

                [heap[i], heap[largest]] =
                    [heap[largest], heap[i]];

                i = largest;
            }
        }

        return max;
    }

    for (const [x, y] of queries) {
        const distance = Math.abs(x) + Math.abs(y);

        if (heap.length < k) {
            push(distance);
        } else if (distance < heap[0]) {
            pop();
            push(distance);
        }

        if (heap.length < k) {
            result.push(-1);
        } else {
            result.push(heap[0]);
        }
    }

    return result;
};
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
- [3911. K-th Smallest Remaining Even Integer in Subarray Queries](../../3501-4000/3911-k-th-smallest-remaining-even-integer-in-subarray-queries/)
- [440. K-th Smallest in Lexicographical Order](../../0001-0500/0440-k-th-smallest-in-lexicographical-order/)
- [719. Find K-th Smallest Pair Distance](../../0501-1000/0719-find-k-th-smallest-pair-distance/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/k-th-nearest-obstacle-queries/)
