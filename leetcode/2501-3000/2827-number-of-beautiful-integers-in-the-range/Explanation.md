# LeetCode 2827: Number of Beautiful Integers in the Range

**LeetCode Problem #2827 — Number of Beautiful Integers in the Range**
Solve LeetCode Number of Beautiful Integers in the Range using JavaScript and Hash Map. This solution finds the optimal result using Complement Lookup / Hash Table Frequency in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Number of Beautiful Integers in the Range |
| LeetCode | #2827 |
| Difficulty | Hard |
| Language | JavaScript |
| Algorithm | Complement Lookup / Hash Table Frequency |
| Data Structure | Dictionary / Hash Map |
| Pattern | Hash Map |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given positive integers `low`, `high`, and `k`.

A number is **beautiful** if it meets both of the following conditions:

The count of even digits in the number is equal to the count of odd digits. 
 The number is divisible by `k`.

Return *the number of beautiful integers in the range* `[low, high]`.

## Constraints
- `0 < low <= high <= 10^9`
- `0 < k <= 20`

## Examples
### Example 1
- **Input:** `low = 10, high = 20, k = 3`
- **Output:** `2`
- **Explanation:** There are 2 beautiful integers in the given range: [12,18]. 
- 12 is beautiful because it contains 1 odd digit and 1 even digit, and is divisible by k = 3.
- 18 is beautiful because it contains 1 odd digit and 1 even digit, and is divisible by k = 3.
Additionally we can see that:
- 16 is not beautiful because it is not divisible by k = 3.
- 15 is not beautiful because it does not contain equal counts even and odd digits.
It can be shown that there are only 2 beautiful integers in the given range.

### Example 2
- **Input:** `low = 1, high = 10, k = 1`
- **Output:** `1`
- **Explanation:** There is 1 beautiful integer in the given range: [10].
- 10 is beautiful because it contains 1 odd digit and 1 even digit, and is divisible by k = 1.
It can be shown that there is only 1 beautiful integer in the given range.

### Example 3
- **Input:** `low = 5, high = 5, k = 2`
- **Output:** `0`
- **Explanation:** There are 0 beautiful integers in the given range.
- 5 is not beautiful because it is not divisible by k = 2 and it does not contain equal even and odd digits.

## Key Insight
Store previously seen elements or their frequencies in a hash map to achieve instant $O(1)$ lookup rather than nested $O(n^2)$ iterations.

## Approach
To solve **Number of Beautiful Integers in the Range**, we observe the problem requirements and utilize the **Array / General** technique. By maintaining a **Array**, we can store elements and their corresponding indices or frequencies. This allows us to look up complements or past values in $O(1)$ time instead of scanning through nested iterations.

## Algorithm
1. Initialize a **Array** to record observed values and indices.
2. Iterate through elements, querying the hash map for complementary conditions.
3. Insert the current element into the hash map if no match is found.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `low = 10, high = 20, k = 3`.
2. **Processing Steps:** We apply **Complement Lookup / Hash Table Frequency** using our **Dictionary / Hash Map**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `2`.
4. **Verification:** There are 2 beautiful integers in the given range: [12,18]. 
- 12 is beautiful because it contains 1 odd digit and 1 even digit, and is divisible by k = 3.
- 18 is beautiful because it contains 1 odd digit and 1 even digit, and is divisible by k = 3.
Additionally we can see that:
- 16 is not beautiful because it is not divisible by k = 3.
- 15 is not beautiful because it does not contain equal counts even and odd digits.
It can be shown that there are only 2 beautiful integers in the given range.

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
var numberOfBeautifulIntegers = function(low, high, k) {

    function countUpTo(limit) {
        let digits = String(limit).split("").map(Number);
        let n = digits.length;
        let memo = new Map();

        function dp(pos, diff, rem, tight, started) {

            if (pos === n) {
                return started && diff === 0 && rem === 0 ? 1 : 0;
            }

            let key = `${pos},${diff},${rem},${tight},${started}`;

            if (memo.has(key)) {
                return memo.get(key);
            }

            let result = 0;
            let maxDigit = tight ? digits[pos] : 9;

            for (let d = 0; d <= maxDigit; d++) {

                let newTight = tight && d === maxDigit;

                if (!started && d === 0) {
                    result += dp(
                        pos + 1,
                        diff,
                        rem,
                        newTight,
                        false
                    );
                } else {

                    let newDiff = diff + (d % 2 === 0 ? 1 : -1);
                    let newRem = (rem * 10 + d) % k;

                    result += dp(
                        pos + 1,
                        newDiff,
                        newRem,
                        newTight,
                        true
                    );
                }
            }

            memo.set(key, result);
            return result;
        }

        return dp(0, 0, 0, true, false);
    }

    return countUpTo(high) - countUpTo(low - 1);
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
- [2554. Maximum Number of Integers to Choose From a Range I](../../2501-3000/2554-maximum-number-of-integers-to-choose-from-a-range-i/)
- [3791. Number of Balanced Integers in a Range](../../3501-4000/3791-number-of-balanced-integers-in-a-range/)
- [1893. Check if All the Integers in a Range Are Covered](../../1501-2000/1893-check-if-all-the-integers-in-a-range-are-covered/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/number-of-beautiful-integers-in-the-range/)
