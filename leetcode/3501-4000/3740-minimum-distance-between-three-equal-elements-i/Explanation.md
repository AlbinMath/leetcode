# LeetCode 3740: Minimum Distance Between Three Equal Elements I

**LeetCode Problem #3740 — Minimum Distance Between Three Equal Elements I**
Solve LeetCode Minimum Distance Between Three Equal Elements I using Python and Hash Map. This solution finds the optimal result using Complement Lookup / Hash Table Frequency in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Distance Between Three Equal Elements I |
| LeetCode | #3740 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | Complement Lookup / Hash Table Frequency |
| Data Structure | Dictionary / Hash Map |
| Pattern | Hash Map |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an integer array `nums`.

A tuple `(i, j, k)` of 3 **distinct** indices is **good** if `nums[i] == nums[j] == nums[k]`.

The **distance** of a **good** tuple is `abs(i - j) + abs(j - k) + abs(k - i)`, where `abs(x)` denotes the **absolute value** of `x`.

Return an integer denoting the **minimum** possible **distance** of a **good** tuple. If no **good** tuples exist, return `-1`.

## Constraints
- `1 <= n == nums.length <= 100`
- `1 <= nums[i] <= n`

## Examples
### Example 1
- **Input:** `nums = [1,2,1,1,3]`
- **Output:** `6`
- **Explanation:** The minimum distance is achieved by the good tuple `(0, 2, 3)`. 

 `(0, 2, 3)` is a good tuple because `nums[0] == nums[2] == nums[3] == 1`. Its distance is `abs(0 - 2) + abs(2 - 3) + abs(3 - 0) = 2 + 1 + 3 = 6`.

### Example 2
- **Input:** `nums = [1,1,2,3,2,1,2]`
- **Output:** `8`
- **Explanation:** The minimum distance is achieved by the good tuple `(2, 4, 6)`. 

 `(2, 4, 6)` is a good tuple because `nums[2] == nums[4] == nums[6] == 2`. Its distance is `abs(2 - 4) + abs(4 - 6) + abs(6 - 2) = 2 + 2 + 4 = 8`.

### Example 3
- **Input:** `nums = [1]`
- **Output:** `-1`
- **Explanation:** There are no good tuples. Therefore, the answer is -1.

## Key Insight
Store previously seen elements or their frequencies in a hash map to achieve instant $O(1)$ lookup rather than nested $O(n^2)$ iterations.

## Approach
To solve **Minimum Distance Between Three Equal Elements I**, we observe the problem requirements and utilize the **Array / General** technique. By maintaining a **Array**, we can store elements and their corresponding indices or frequencies. This allows us to look up complements or past values in $O(1)$ time instead of scanning through nested iterations.

## Algorithm
1. Initialize a **Array** to record observed values and indices.
2. Iterate through elements, querying the hash map for complementary conditions.
3. Insert the current element into the hash map if no match is found.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,2,1,1,3]`.
2. **Processing Steps:** We apply **Complement Lookup / Hash Table Frequency** using our **Dictionary / Hash Map**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `6`.
4. **Verification:** The minimum distance is achieved by the good tuple `(0, 2, 3)`. 

 `(0, 2, 3)` is a good tuple because `nums[0] == nums[2] == nums[3] == 1`. Its distance is `abs(0 - 2) + abs(2 - 3) + abs(3 - 0) = 2 + 1 + 3 = 6`.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(n) — Memory footprint corresponds to auxiliary storage for Dictionary / Hash Map.

## Pattern
**Hash Map**

## Topics
- Hash Table
- Array
- Complement Lookup

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
from collections import defaultdict

class Solution:
    def minimumDistance(self, nums):
        pos = defaultdict(list)
        for i, x in enumerate(nums):
            pos[x].append(i)
        ans = float('inf')
        for idx in pos.values():
            for t in range(len(idx) - 2):
                ans = min(ans, 2 * (idx[t + 2] - idx[t]))
        return -1 if ans == float('inf') else ans
```

## Why This Works
By utilizing **Hash Map**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Using the same element twice.
2. Checking the map before inserting elements in the correct order.
3. Inefficient hash functions or unnecessary duplicate key updates.

## Interview Notes
- **Tests:** Hash map usage, complement/frequency lookup, and $O(n)$ time optimization.
- **Follow-up:** Can you solve the problem in $O(1)$ extra space if the input array is sorted?

## Related Problems
- [3741. Minimum Distance Between Three Equal Elements II](../../3501-4000/3741-minimum-distance-between-three-equal-elements-ii/)
- [1509. Minimum Difference Between Largest and Smallest Value in Three Moves](../../1501-2000/1509-minimum-difference-between-largest-and-smallest-value-in-three-moves/)
- [3190. Find Minimum Operations to Make All Elements Divisible by Three](../../3001-3500/3190-find-minimum-operations-to-make-all-elements-divisible-by-three/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-distance-between-three-equal-elements-i/)
