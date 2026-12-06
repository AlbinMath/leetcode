# LeetCode 2815: Max Pair Sum in an Array

**LeetCode Problem #2815 — Max Pair Sum in an Array**
Solve LeetCode Max Pair Sum in an Array using JavaScript and Hash Map. This solution finds the optimal result using Complement Lookup / Hash Table Frequency in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Max Pair Sum in an Array |
| LeetCode | #2815 |
| Difficulty | Easy |
| Language | JavaScript |
| Algorithm | Complement Lookup / Hash Table Frequency |
| Data Structure | Dictionary / Hash Map |
| Pattern | Hash Map |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an integer array `nums`. You have to find the **maximum** sum of a pair of numbers from `nums` such that the **largest digit **in both numbers is equal.

For example, 2373 is made up of three distinct digits: 2, 3, and 7, where 7 is the largest among them.

Return the **maximum** sum or -1 if no such pair exists.

## Constraints
- `2 <= nums.length <= 100`
- `1 <= nums[i] <= 10^4`

## Examples
### Example 1
- **Input:** `nums = [112,131,411]`
- **Output:** `-1`
- **Explanation:** Each numbers largest digit in order is [2,3,4].

### Example 2
- **Input:** `nums = [2536,1613,3366,162]`
- **Output:** `5902`
- **Explanation:** All the numbers have 6 as their largest digit, so the answer is 2536 + 3366 = 5902.

### Example 3
- **Input:** `nums = [51,71,17,24,42]`
- **Output:** `88`
- **Explanation:** Each number's largest digit in order is [5,7,7,4,4]. 

 So we have only two possible pairs, 71 + 17 = 88 and 24 + 42 = 66.

## Key Insight
Store previously seen elements or their frequencies in a hash map to achieve instant $O(1)$ lookup rather than nested $O(n^2)$ iterations.

## Approach
To solve **Max Pair Sum in an Array**, we observe the problem requirements and utilize the **Array / General** technique. By maintaining a **Array**, we can store elements and their corresponding indices or frequencies. This allows us to look up complements or past values in $O(1)$ time instead of scanning through nested iterations.

## Algorithm
1. Initialize a **Array** to record observed values and indices.
2. Iterate through elements, querying the hash map for complementary conditions.
3. Insert the current element into the hash map if no match is found.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [112,131,411]`.
2. **Processing Steps:** We apply **Complement Lookup / Hash Table Frequency** using our **Dictionary / Hash Map**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `-1`.
4. **Verification:** Each numbers largest digit in order is [2,3,4].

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
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var maxSum = function(nums) {
    let map = new Map();
    let ans = -1;

    for (let num of nums) {
        let maxDigit = 0;
        let temp = num;

        while (temp > 0) {
            maxDigit = Math.max(maxDigit, temp % 10);
            temp = Math.floor(temp / 10);
        }

        if (map.has(maxDigit)) {
            ans = Math.max(ans, map.get(maxDigit) + num)
            map.set(maxDigit, Math.max(map.get(maxDigit), num));
        } else {
            map.set(maxDigit, num);
        }
    }

    return ans;
};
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
- [1877. Minimize Maximum Pair Sum in Array](../../1501-2000/1877-minimize-maximum-pair-sum-in-array/)
- [2342. Max Sum of a Pair With Equal Sum of Digits](../../2001-2500/2342-max-sum-of-a-pair-with-equal-sum-of-digits/)
- [2856. Minimum Array Length After Pair Removals](../../2501-3000/2856-minimum-array-length-after-pair-removals/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/max-pair-sum-in-an-array/)
