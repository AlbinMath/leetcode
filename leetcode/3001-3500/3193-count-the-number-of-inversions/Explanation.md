# LeetCode 3193: Count the Number of Inversions

**LeetCode Problem #3193 — Count the Number of Inversions**
Solve LeetCode Count the Number of Inversions using JavaScript and Sliding Window. This solution finds the optimal result using Dynamic Sliding Window Traversal in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count the Number of Inversions |
| LeetCode | #3193 |
| Difficulty | Hard |
| Language | JavaScript |
| Algorithm | Dynamic Sliding Window Traversal |
| Data Structure | Array / Hash Set |
| Pattern | Sliding Window |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer `n` and a 2D array `requirements`, where `requirements[i] = [end_i, cnt_i]` represents the end index and the **inversion** count of each requirement.

A pair of indices `(i, j)` from an integer array `nums` is called an **inversion** if:

`i < j` and `nums[i] > nums[j]`

Return the number of permutations `perm` of `[0, 1, 2, ..., n - 1]` such that for **all** `requirements[i]`, `perm[0..end_i]` has exactly `cnt_i` inversions.

Since the answer may be very large, return it **modulo** `10^9 + 7`.

## Constraints
- `2 <= n <= 300`
- `1 <= requirements.length <= n`
- `requirements[i] = [end_i, cnt_i]`
- `0 <= end_i <= n - 1`
- `0 <= cnt_i <= 400`
- The input is generated such that there is at least one `i` such that `end_i == n - 1`.
- The input is generated such that all `end_i` are unique.

## Examples
### Example 1
- **Input:** `n = 3, requirements = [[2,2],[0,0]]`
- **Output:** `2`
- **Explanation:** The two permutations are: 

 
 `[2, 0, 1]`

 
 Prefix `[2, 0, 1]` has inversions `(0, 1)` and `(0, 2)`. 
 Prefix `[2]` has 0 inversions. 
 
 
 `[1, 2, 0]`
 
 Prefix `[1, 2, 0]` has inversions `(0, 2)` and `(1, 2)`. 
 Prefix `[1]` has 0 inversions.

### Example 2
- **Input:** `n = 3, requirements = [[2,2],[1,1],[0,0]]`
- **Output:** `1`
- **Explanation:** The only satisfying permutation is `[2, 0, 1]`: 

 
 Prefix `[2, 0, 1]` has inversions `(0, 1)` and `(0, 2)`. 
 Prefix `[2, 0]` has an inversion `(0, 1)`. 
 Prefix `[2]` has 0 inversions.

### Example 3
- **Input:** `n = 2, requirements = [[0,0],[1,0]]`
- **Output:** `1`
- **Explanation:** The only satisfying permutation is `[0, 1]`: 

 
 Prefix `[0]` has 0 inversions. 
 Prefix `[0, 1]` has no inversions.

## Key Insight
Maintain a dynamic contiguous window with two pointers (`left` and `right`), expanding to include new elements and shrinking when window invariants are violated.

## Approach
To solve **Count the Number of Inversions**, we observe the problem requirements and utilize the **Array / General** technique. By maintaining a **Array**, we can store elements and their corresponding indices or frequencies. This allows us to look up complements or past values in $O(1)$ time instead of scanning through nested iterations.

## Algorithm
1. Initialize a **Array** to record observed values and indices.
2. Iterate through elements, querying the hash map for complementary conditions.
3. Insert the current element into the hash map if no match is found.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 3, requirements = [[2,2],[0,0]]`.
2. **Processing Steps:** We apply **Dynamic Sliding Window Traversal** using our **Array / Hash Set**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `2`.
4. **Verification:** The two permutations are: 

 
 `[2, 0, 1]`

 
 Prefix `[2, 0, 1]` has inversions `(0, 1)` and `(0, 2)`. 
 Prefix `[2]` has 0 inversions. 
 
 
 `[1, 2, 0]`
 
 Prefix `[1, 2, 0]` has inversions `(0, 2)` and `(1, 2)`. 
 Prefix `[1]` has 0 inversions.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Array / Hash Set.

## Pattern
**Sliding Window**

## Topics
- Sliding Window
- Two Pointers
- Subarrays

## Language
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var numberOfPermutations = function(n, requirements) {
    const MOD = 1000000007;
    const required = new Map();
    let maxInv = 0;

    for (const [end, cnt] of requirements) {
        required.set(end, cnt);
        maxInv = Math.max(maxInv, cnt);
    }
    let dp = new Array(maxInv + 1).fill(0);
    dp[0] = 1;
    for (let len = 1; len <= n; len++) {
        const next = new Array(maxInv + 1).fill(0);
        let window = 0;
        for (let j = 0; j <= maxInv; j++) {
            window = (window + dp[j]) % MOD;
            if (j >= len) {
                window = (window - dp[j - len] + MOD) % MOD;
            }
            next[j] = window;
        }
        const end = len - 1;
        if (required.has(end)) {
            const target = required.get(end);
            for (let j = 0; j <= maxInv; j++) {
                if (j !== target) {
                    next[j] = 0;
                }
            }
        }
        dp = next;
    }

    return dp[required.get(n - 1)];
};
```

## Why This Works
By utilizing **Sliding Window**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Shrinking the window too late or missing invalid state checks.
2. Forgetting to update window metrics (e.g. char counts) during contraction.
3. Misinterpreting fixed vs variable window requirements.

## Interview Notes
- **Tests:** Two-pointer window management, state tracking, and contiguous subarray analysis.
- **Follow-up:** How do you handle non-positive integer values in subarray sum windows?

## Related Problems
- [1248. Count Number of Nice Subarrays](../../1001-1500/1248-count-number-of-nice-subarrays/)
- [1395. Count Number of Teams](../../1001-1500/1395-count-number-of-teams/)
- [1684. Count the Number of Consistent Strings](../../1501-2000/1684-count-the-number-of-consistent-strings/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-the-number-of-inversions/)
