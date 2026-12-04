# LeetCode 2801: Count Stepping Numbers in Range

**LeetCode Problem #2801 — Count Stepping Numbers in Range**
Solve LeetCode Count Stepping Numbers in Range using JavaScript and Hash Map. This solution finds the optimal result using Complement Lookup / Hash Table Frequency in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count Stepping Numbers in Range |
| LeetCode | #2801 |
| Difficulty | Hard |
| Language | JavaScript |
| Algorithm | Complement Lookup / Hash Table Frequency |
| Data Structure | Dictionary / Hash Map |
| Pattern | Hash Map |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
Given two positive integers `low` and `high` represented as strings, find the count of **stepping numbers** in the inclusive range `[low, high]`.

A **stepping number** is an integer such that all of its adjacent digits have an absolute difference of **exactly** `1`.

Return *an integer denoting the count of stepping numbers in the inclusive range* `[low, high]`*. *

Since the answer may be very large, return it **modulo** `10^9 + 7`.

**Note:** A stepping number should not have a leading zero.

## Constraints
- `1 <= int(low) <= int(high) < 10^100`
- `1 <= low.length, high.length <= 100`
- `low` and `high` consist of only digits.
- `low` and `high` don't have any leading zeros.

## Examples
### Example 1
- **Input:** `low = "1", high = "11"`
- **Output:** `10`
- **Explanation:** The stepping numbers in the range [1,11] are 1, 2, 3, 4, 5, 6, 7, 8, 9 and 10. There are a total of 10 stepping numbers in the range. Hence, the output is 10.

### Example 2
- **Input:** `low = "90", high = "101"`
- **Output:** `2`
- **Explanation:** The stepping numbers in the range [90,101] are 98 and 101. There are a total of 2 stepping numbers in the range. Hence, the output is 2.

## Key Insight
Store previously seen elements or their frequencies in a hash map to achieve instant $O(1)$ lookup rather than nested $O(n^2)$ iterations.

## Approach
To solve **Count Stepping Numbers in Range**, we observe the problem requirements and utilize the **Array / General** technique. By maintaining a **Array**, we can store elements and their corresponding indices or frequencies. This allows us to look up complements or past values in $O(1)$ time instead of scanning through nested iterations.

## Algorithm
1. Initialize a **Array** to record observed values and indices.
2. Iterate through elements, querying the hash map for complementary conditions.
3. Insert the current element into the hash map if no match is found.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `low = "1", high = "11"`.
2. **Processing Steps:** We apply **Complement Lookup / Hash Table Frequency** using our **Dictionary / Hash Map**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `10`.
4. **Verification:** The stepping numbers in the range [1,11] are 1, 2, 3, 4, 5, 6, 7, 8, 9 and 10. There are a total of 10 stepping numbers in the range. Hence, the output is 10.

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
var countSteppingNumbers = function(low, high) {
    const MOD = 1000000007n;

    function countUpTo(limit) {
        const digits = limit.split("").map(Number);
        const n = digits.length;
        const memo = new Map();

        function dp(pos, prev, tight, started) {
            if (pos === n) {
                return started ? 1n : 0n;
            }

            const key = `${pos},${prev},${tight},${started}`;

            if (memo.has(key)) {
                return memo.get(key);
            }

            let result = 0n;
            const maxDigit = tight ? digits[pos] : 9;

            for (let d = 0; d <= maxDigit; d++) {
                const newTight = tight && d === maxDigit;

                // Leading zeros
                if (!started && d === 0) {
                    result += dp(pos + 1, 10, newTight, false);
                }
                // First digit
                else if (!started) {
                    result += dp(pos + 1, d, newTight, true);
                }
                // Adjacent digits must differ by exactly 1
                else if (Math.abs(d - prev) === 1) {
                    result += dp(pos + 1, d, newTight, true);
                }

                result %= MOD;
            }

            memo.set(key, result);
            return result;
        }

        return dp(0, 10, true, false);
    }

    function decrement(str) {
        let arr = str.split("");
        let i = arr.length - 1;

        while (arr[i] === "0") {
            arr[i] = "9";
            i--;
        }

        arr[i] = String(Number(arr[i]) - 1);

        while (arr.length > 1 && arr[0] === "0") {
            arr.shift();
        }

        return arr.join("");
    }

    const belowLow = decrement(low);

    const result = (countUpTo(high) - countUpTo(belowLow) + MOD) % MOD;

    return Number(result);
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
- [1523. Count Odd Numbers in an Interval Range](../../1501-2000/1523-count-odd-numbers-in-an-interval-range/)
- [3869. Count Fancy Numbers in a Range](../../3501-4000/3869-count-fancy-numbers-in-a-range/)
- [315. Count of Smaller Numbers After Self](../../0001-0500/0315-count-of-smaller-numbers-after-self/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-stepping-numbers-in-range/)
