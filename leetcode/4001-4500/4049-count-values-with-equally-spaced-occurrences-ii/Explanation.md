# LeetCode 4049: Count Values With Equally Spaced Occurrences II

**LeetCode Problem #4049 — Count Values With Equally Spaced Occurrences II**
Solve LeetCode Count Values With Equally Spaced Occurrences II using JavaScript and Hash Map. This solution finds the optimal result using Complement Lookup / Hash Table Frequency in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count Values With Equally Spaced Occurrences II |
| LeetCode | #4049 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | Complement Lookup / Hash Table Frequency |
| Data Structure | Dictionary / Hash Map |
| Pattern | Hash Map |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an integer array `nums`.

An integer `x` is called **special** if:

`x` appears **at least three** times in `nums`. 
 **All** occurrences of `x` are **equally spaced** in `nums`. In other words, if all occurrences of `x` are at indices `i_1 < i_2 < ... < i_m`, then `i_2 - i_1 = i_3 - i_2 = ... = i_m - i_m-1`.

Return the number of **distinct** special integers in `nums`.

## Constraints
- `3 <= nums.length <= 10^5`
- `1 <= nums[i] <= 10^9`

## Examples
### Example 1
- **Input:** `nums = [1,8,1,5,1,5,8,5]`
- **Output:** `2`
- **Explanation:** 1 is special because it occurs at equally spaced indices 0, 2, and 4. 
 5 is special because it occurs at equally spaced indices 3, 5, and 7. 
 8 is not special because it occurs only twice. 
 

 Therefore, the answer is 2.

### Example 2
- **Input:** `nums = [8,8,8,8]`
- **Output:** `1`
- **Explanation:** 8 is special because it occurs at equally spaced indices 0, 1, 2, and 3. Therefore, the answer is 1.

### Example 3
- **Input:** `nums = [8,6,6,8,8]`
- **Output:** `0`
- **Explanation:** 8 occurs at indices 0, 3, and 4, which are not equally spaced. 6 occurs only twice. Therefore, no integer is special.

## Key Insight
Store previously seen elements or their frequencies in a hash map to achieve instant $O(1)$ lookup rather than nested $O(n^2)$ iterations.

## Approach
To solve **Count Values With Equally Spaced Occurrences II**, we observe the problem requirements and utilize the **Array / General** technique. By maintaining a **Array**, we can store elements and their corresponding indices or frequencies. This allows us to look up complements or past values in $O(1)$ time instead of scanning through nested iterations.

## Algorithm
1. Initialize a **Array** to record observed values and indices.
2. Iterate through elements, querying the hash map for complementary conditions.
3. Insert the current element into the hash map if no match is found.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,8,1,5,1,5,8,5]`.
2. **Processing Steps:** We apply **Complement Lookup / Hash Table Frequency** using our **Dictionary / Hash Map**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `2`.
4. **Verification:** 1 is special because it occurs at equally spaced indices 0, 2, and 4. 
 5 is special because it occurs at equally spaced indices 3, 5, and 7. 
 8 is not special because it occurs only twice. 
 

 Therefore, the answer is 2.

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
var countSpecialIntegers = function(nums) {
    const positions = new Map();

    for (let i = 0; i < nums.length; i++) {
        if (!positions.has(nums[i])) {
            positions.set(nums[i], []);
        }

        positions.get(nums[i]).push(i);
    }

    let answer = 0;

    for (const indices of positions.values()) {
        if (indices.length < 3) continue;

        const gap = indices[1] - indices[0];
        let special = true;

        for (let i = 2; i < indices.length; i++) {
            if (indices[i] - indices[i - 1] !== gap) {
                special = false;
                break;
            }
        }

        if (special) {
            answer++;
        }
    }

    return answer;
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
- [4048. Count Values With Equally Spaced Occurrences I](../../4001-4500/4048-count-values-with-equally-spaced-occurrences-i/)
- [3759. Count Elements With at Least K Greater Values](../../3501-4000/3759-count-elements-with-at-least-k-greater-values/)
- [3926. Count Valid Word Occurrences](../../3501-4000/3926-count-valid-word-occurrences/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-values-with-equally-spaced-occurrences-ii/)
