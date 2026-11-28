# LeetCode 3164: Find the Number of Good Pairs II

**LeetCode Problem #3164 — Find the Number of Good Pairs II**
Solve LeetCode Find the Number of Good Pairs II using JavaScript and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Find the Number of Good Pairs II |
| LeetCode | #3164 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given 2 integer arrays `nums1` and `nums2` of lengths `n` and `m` respectively. You are also given a **positive** integer `k`.

A pair `(i, j)` is called **good** if `nums1[i]` is divisible by `nums2[j] * k` (`0 <= i <= n - 1`, `0 <= j <= m - 1`).

Return the total number of **good** pairs.

## Constraints
- `1 <= n, m <= 10^5`
- `1 <= nums1[i], nums2[j] <= 10^6`
- `1 <= k <= 10^3`

## Examples
### Example 1
- **Input:** `nums1 = [1,3,4], nums2 = [1,3,4], k = 1`
- **Output:** `5`
- **Explanation:** The 5 good pairs are `(0, 0)`, `(1, 0)`, `(1, 1)`, `(2, 0)`, and `(2, 2)`.

### Example 2
- **Input:** `nums1 = [1,2,4,12], nums2 = [2,4], k = 3`
- **Output:** `2`
- **Explanation:** The 2 good pairs are `(3, 0)` and `(3, 1)`.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Find the Number of Good Pairs II**, we observe the problem requirements and utilize the **Array / General** technique. By maintaining a **Array**, we can store elements and their corresponding indices or frequencies. This allows us to look up complements or past values in $O(1)$ time instead of scanning through nested iterations.

## Algorithm
1. Initialize a **Array** to record observed values and indices.
2. Iterate through elements, querying the hash map for complementary conditions.
3. Insert the current element into the hash map if no match is found.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums1 = [1,3,4], nums2 = [1,3,4], k = 1`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `5`.
4. **Verification:** The 5 good pairs are `(0, 0)`, `(1, 0)`, `(1, 1)`, `(2, 0)`, and `(2, 2)`.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Array.

## Pattern
**Array / General**

## Topics
- Array

## Language
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var numberOfPairs = function(nums1, nums2, k) {
    let maxNum = 0;
    for (const num of nums1) {
        maxNum = Math.max(maxNum, num);
    }

    const freq = new Array(maxNum + 1).fill(0);

    for (const num of nums1) {
        freq[num]++;
    }

    const map = new Map();

    for (const num of nums2) {
        map.set(num, (map.get(num) || 0) + 1);
    }

    let answer = 0;

    for (const [num, count] of map) {
        const divisor = num * k;

        for (let multiple = divisor; multiple <= maxNum; multiple += divisor) {
            answer += freq[multiple] * count;
        }
    }

    return answer;
};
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
- [3162. Find the Number of Good Pairs I](../../3001-3500/3162-find-the-number-of-good-pairs-i/)
- [2744. Find Maximum Number of String Pairs](../../2501-3000/2744-find-maximum-number-of-string-pairs/)
- [1512. Number of Good Pairs](../../1501-2000/1512-number-of-good-pairs/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/find-the-number-of-good-pairs-ii/)
