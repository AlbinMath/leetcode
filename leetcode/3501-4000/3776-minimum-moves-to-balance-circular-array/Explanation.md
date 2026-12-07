# LeetCode 3776: Minimum Moves to Balance Circular Array

**LeetCode Problem #3776 — Minimum Moves to Balance Circular Array**
Solve LeetCode Minimum Moves to Balance Circular Array using JavaScript and Two Pointers. This solution finds the optimal result using Two Pointer Convergence & Scanning in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Moves to Balance Circular Array |
| LeetCode | #3776 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | Two Pointer Convergence & Scanning |
| Data Structure | Array |
| Pattern | Two Pointers |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a **circular** array `balance` of length `n`, where `balance[i]` is the net balance of person `i`.

In one move, a person can transfer **exactly** 1 unit of balance to either their left or right neighbor.

Return the **minimum** number of moves required so that every person has a **non-negative** balance. If it is impossible, return `-1`.

**Note**: You are guaranteed that **at most** 1 index has a **negative** balance initially.

## Constraints
- `1 <= n == balance.length <= 10^5`
- `-10^9 <= balance[i] <= 10^9`
- There is at most one negative value in `balance` initially.

## Examples
### Example 1
- **Input:** `balance = [5,1,-4]`
- **Output:** `4`
- **Explanation:** One optimal sequence of moves is: 

 
 Move 1 unit from `i = 1` to `i = 2`, resulting in `balance = [5, 0, -3]` 
 Move 1 unit from `i = 0` to `i = 2`, resulting in `balance = [4, 0, -2]` 
 Move 1 unit from `i = 0` to `i = 2`, resulting in `balance = [3, 0, -1]` 
 Move 1 unit from `i = 0` to `i = 2`, resulting in `balance = [2, 0, 0]` 
 

 Thus, the minimum number of moves required is 4.

### Example 2
- **Input:** `balance = [1,2,-5,2]`
- **Output:** `6`
- **Explanation:** One optimal sequence of moves is: 

 
 Move 1 unit from `i = 1` to `i = 2`, resulting in `balance = [1, 1, -4, 2]` 
 Move 1 unit from `i = 1` to `i = 2`, resulting in `balance = [1, 0, -3, 2]` 
 Move 1 unit from `i = 3` to `i = 2`, resulting in `balance = [1, 0, -2, 1]` 
 Move 1 unit from `i = 3` to `i = 2`, resulting in `balance = [1, 0, -1, 0]` 
 Move 1 unit from `i = 0` to `i = 1`, resulting in `balance = [0, 1, -1, 0]` 
 Move 1 unit from `i = 1` to `i = 2`, resulting in `balance = [0, 0, 0, 0]` 
 

 Thus, the minimum number of moves required is 6.​​​

### Example 3
- **Input:** `balance = [-3,2]`
- **Output:** `-1`

## Key Insight
Use two pointers moving toward each other or in parallel to process elements in a single pass without quadratic nested loops.

## Approach
To solve **Minimum Moves to Balance Circular Array**, we observe the problem requirements and utilize the **Array / General** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `balance = [5,1,-4]`.
2. **Processing Steps:** We apply **Two Pointer Convergence & Scanning** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `4`.
4. **Verification:** One optimal sequence of moves is: 

 
 Move 1 unit from `i = 1` to `i = 2`, resulting in `balance = [5, 0, -3]` 
 Move 1 unit from `i = 0` to `i = 2`, resulting in `balance = [4, 0, -2]` 
 Move 1 unit from `i = 0` to `i = 2`, resulting in `balance = [3, 0, -1]` 
 Move 1 unit from `i = 0` to `i = 2`, resulting in `balance = [2, 0, 0]` 
 

 Thus, the minimum number of moves required is 4.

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
var minMoves = function(balance) {
    const n = balance.length;

    let total = 0;
    let negativeIndex = -1;

    for (let i = 0; i < n; i++) {
        total += balance[i];

        if (balance[i] < 0) {
            negativeIndex = i;
        }
    }

    if (total < 0) return -1;

    if (negativeIndex === -1) return 0;

    let needed = -balance[negativeIndex];
    let moves = 0;

    for (let distance = 1; distance <= Math.floor(n / 2); distance++) {
        const left = (negativeIndex - distance + n) % n;
        const right = (negativeIndex + distance) % n;

        const indices = left === right ? [left] : [left, right];

        for (const index of indices) {
            const available = balance[index];
            const take = Math.min(needed, available);

            moves += take * distance;
            needed -= take;

            if (needed === 0) return moves;
        }
    }

    return -1;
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
- [2808. Minimum Seconds to Equalize a Circular Array](../../2501-3000/2808-minimum-seconds-to-equalize-a-circular-array/)
- [453. Minimum Moves to Equal Array Elements](../../0001-0500/0453-minimum-moves-to-equal-array-elements/)
- [462. Minimum Moves to Equal Array Elements II](../../0001-0500/0462-minimum-moves-to-equal-array-elements-ii/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-moves-to-balance-circular-array/)
