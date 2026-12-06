# LeetCode 4116: Assign Umbrella on Rainy Days

**LeetCode Problem #4116 — Assign Umbrella on Rainy Days**
Solve LeetCode Assign Umbrella on Rainy Days using Python and Two Pointers. This solution finds the optimal result using Two Pointer Convergence & Scanning in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Assign Umbrella on Rainy Days |
| LeetCode | #4116 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | Two Pointer Convergence & Scanning |
| Data Structure | Array |
| Pattern | Two Pointers |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a **binary array** `rain` of length `n`, where `rain[i] == 1` means it rains on day `i`, and `rain[i] == 0` means it does not.

Alice and Bob share a **single umbrella** over these `n` days. On each day `i`:

Alice needs the umbrella on day `i` if `rain[i] == rain[i + 1] == 1` for `0 <= i < n - 1`. 
 Bob needs the umbrella if `rain[i] == 1`. 
 **At most one** of them can receive the umbrella. 
 If only one person needs it, that person receives it. 
 If **both** need it, it goes to whoever has received it **fewer** times so far. If they are **tied**, it goes to Alice. 
 If neither needs it, no one receives it.

A person's count **increases** only on a day they receive the umbrella. Initially, both counts are 0.

Return a string array `answer` of length `n`, where `answer[i]` is `"Alice"`, `"Bob"`, or `"None"`, denoting who receives the umbrella on day `i`.

A **binary array** is an array that contains only 0 and 1.

## Constraints
- `1 <= n == rain.length <= 100`
- `rain[i]` is either 0 or 1.

## Examples
### Example 1
- **Input:** `rain = [1,1,0,1,1]`
- **Output:** `["Alice","Bob","None","Alice","Bob"]`
- **Explanation:** Day 0: `rain[0] == 1` and `rain[1] == 1`, so both need it. Counts are tied, so Alice receives it. 
 Day 1: `rain[1] == 1`, so Bob needs it, but `rain[2] == 0`, so Alice does not need it. Therefore Bob receives it. 
 Day 2: No rain, so no one receives it. 
 Day 3: `rain[3] == 1` and `rain[4] == 1`, so both need it. Counts are tied at 1, so Alice receives it. 
 Day 4: Last day, so only Bob needs it, and he receives it. 
 Therefore, `answer = ["Alice", "Bob", "None", "Alice", "Bob"]`.

### Example 2
- **Input:** `rain = [0,1,0,1]`
- **Output:** `["None","Bob","None","Bob"]`
- **Explanation:** It never rains on two consecutive days, so Alice never needs the umbrella. 
 Bob receives it on days 1 and 3, and no one receives it on days 0 and 2. 
 Therefore, `answer = ["None", "Bob", "None", "Bob"]`.

## Key Insight
Use two pointers moving toward each other or in parallel to process elements in a single pass without quadratic nested loops.

## Approach
To solve **Assign Umbrella on Rainy Days**, we observe the problem requirements and utilize the **Array / General** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `rain = [1,1,0,1,1]`.
2. **Processing Steps:** We apply **Two Pointer Convergence & Scanning** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `["Alice","Bob","None","Alice","Bob"]`.
4. **Verification:** Day 0: `rain[0] == 1` and `rain[1] == 1`, so both need it. Counts are tied, so Alice receives it. 
 Day 1: `rain[1] == 1`, so Bob needs it, but `rain[2] == 0`, so Alice does not need it. Therefore Bob receives it. 
 Day 2: No rain, so no one receives it. 
 Day 3: `rain[3] == 1` and `rain[4] == 1`, so both need it. Counts are tied at 1, so Alice receives it. 
 Day 4: Last day, so only Bob needs it, and he receives it. 
 Therefore, `answer = ["Alice", "Bob", "None", "Alice", "Bob"]`.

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
    def assignUmbrella(self, rain):
        n = len(rain)
        a = b = 0
        ans = []
        for i in range(n):
            if rain[i] == 0:
                ans.append("None")
                continue
            alice = i < n - 1 and rain[i + 1] == 1
            if alice:
                if a <= b:
                    ans.append("Alice")
                    a += 1
                else:
                    ans.append("Bob")
                    b += 1
            else:
                ans.append("Bob")
                b += 1
        return ans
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
- [957. Prison Cells After N Days](../../0501-1000/0957-prison-cells-after-n-days/)
- [1011. Capacity To Ship Packages Within D Days](../../1001-1500/1011-capacity-to-ship-packages-within-d-days/)
- [1141. User Activity for the Past 30 Days I](../../1001-1500/1141-user-activity-for-the-past-30-days-i/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/assign-umbrella-on-rainy-days/)
