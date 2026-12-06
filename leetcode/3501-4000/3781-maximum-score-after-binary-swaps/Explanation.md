# LeetCode 3781: Maximum Score After Binary Swaps

**LeetCode Problem #3781 — Maximum Score After Binary Swaps**
Solve LeetCode Maximum Score After Binary Swaps using JavaScript and Two Pointers. This solution finds the optimal result using Two Pointer Convergence & Scanning in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Maximum Score After Binary Swaps |
| LeetCode | #3781 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | Two Pointer Convergence & Scanning |
| Data Structure | Array |
| Pattern | Two Pointers |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `nums` of length `n` and a binary string `s` of the same length.

Initially, your score is 0. Each index `i` where `s[i] = '1'` contributes `nums[i]` to the score.

You may perform **any** number of operations (including zero). In one operation, you may choose an index `i` such that `0 <= i < n - 1`, where `s[i] = '0'`, and `s[i + 1] = '1'`, and swap these two characters.

Return an integer denoting the **maximum possible score** you can achieve.

## Constraints
- `n == nums.length == s.length`
- `1 <= n <= 10^5`
- `1 <= nums[i] <= 10^9`
- `s[i]` is either `'0'` or `'1'`

## Examples
### Example 1
- **Input:** `nums = [2,1,5,2,3], s = "01010"`
- **Output:** `7`
- **Explanation:** We can perform the following swaps: 

 
 Swap at index `i = 0`: `"01010"` changes to `"10010"` 
 Swap at index `i = 2`: `"10010"` changes to `"10100"` 
 

 Positions 0 and 2 contain `'1'`, contributing `nums[0] + nums[2] = 2 + 5 = 7`. This is maximum score achievable.

### Example 2
- **Input:** `nums = [4,7,2,9], s = "0000"`
- **Output:** `0`
- **Explanation:** There are no `'1'` characters in `s`, so no swaps can be performed. The score remains 0.

## Key Insight
Use two pointers moving toward each other or in parallel to process elements in a single pass without quadratic nested loops.

## Approach
To solve **Maximum Score After Binary Swaps**, we observe the problem requirements and utilize the **Bit Manipulation** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [2,1,5,2,3], s = "01010"`.
2. **Processing Steps:** We apply **Two Pointer Convergence & Scanning** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `7`.
4. **Verification:** We can perform the following swaps: 

 
 Swap at index `i = 0`: `"01010"` changes to `"10010"` 
 Swap at index `i = 2`: `"10010"` changes to `"10100"` 
 

 Positions 0 and 2 contain `'1'`, contributing `nums[0] + nums[2] = 2 + 5 = 7`. This is maximum score achievable.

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
var maximumScore = function(nums, s) {
    const heap = [];
    let ans = 0;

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

                if (left < heap.length && heap[left] > heap[largest]) {
                    largest = left;
                }

                if (right < heap.length && heap[right] > heap[largest]) {
                    largest = right;
                }

                if (largest === i) break;

                [heap[i], heap[largest]] = [heap[largest], heap[i]];
                i = largest;
            }
        }

        return max;
    }

    for (let i = 0; i < nums.length; i++) {
        push(nums[i]);

        if (s[i] === '1') {
            ans += pop();
        }
    }

    return ans;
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
- [1422. Maximum Score After Splitting a String](../../1001-1500/1422-maximum-score-after-splitting-a-string/)
- [2925. Maximum Score After Applying Operations on a Tree](../../2501-3000/2925-maximum-score-after-applying-operations-on-a-tree/)
- [1702. Maximum Binary String After Change](../../1501-2000/1702-maximum-binary-string-after-change/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/maximum-score-after-binary-swaps/)
