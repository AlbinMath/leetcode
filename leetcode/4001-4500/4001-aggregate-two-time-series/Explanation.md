# LeetCode 4001: Aggregate Two Time Series

**LeetCode Problem #4001 — Aggregate Two Time Series**
Solve LeetCode Aggregate Two Time Series using JavaScript and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Aggregate Two Time Series |
| LeetCode | #4001 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given two 2D integer arrays `series1` and `series2`.

Each element in both series is of the form `[timestamp, value]`, where:

`timestamp` is an integer representing the time. 
 `value` is an integer representing the value at that timestamp.

Each array is sorted in strictly increasing order of `timestamp`.

For any timestamp **not present** in a series, its value is taken from the **next available timestamp** in the same series if one exists. Otherwise, its value is considered 0.

The **aggregated series** is formed by summing the corresponding values from both series at every timestamp that appears in either series.

Return the **aggregated series** as a 2D integer array of `[timestamp, summedValue]` pairs, sorted in **strictly increasing** order of timestamp.

## Constraints
- `1 <= series1.length, series2.length <= 10^5`
- `series1[i].length == series2[i].length == 2`
- `1 <= series1[i][0], series2[i][0] <= 10^9`
- `1 <= series1[i][1], series2[i][1] <= 10^9`
- Each series is sorted in strictly increasing order of `timestamp`.

## Examples
### Example 1
- **Input:** `series1 = [[1,3],[4,1]], series2 = [[2,2],[5,2]]`
- **Output:** `[[1,5],[2,3],[4,3],[5,2]]`
- **Explanation:** Timestamp 
 `series1` 
 `series2` 
 `summedValue` 
 
 
 1 
 3 
 2 
 5 
 
 
 2 
 1 
 2 
 3 
 
 
 4 
 1 
 2 
 3 
 
 
 5 
 0 
 2 
 2 
 
 
 

 Thus, the aggregated series is `[[1, 5], [2, 3], [4, 3], [5, 2]]`.

### Example 2
- **Input:** `series1 = [[1,5],[3,1]], series2 = [[2,2]]`
- **Output:** `[[1,7],[2,3],[3,1]]`
- **Explanation:** Timestamp 
 `series1` 
 `series2` 
 `summedValue` 
 
 
 1 
 5 
 2 
 7 
 
 
 2 
 1 
 2 
 3 
 
 
 3 
 1 
 0 
 1 
 
 
 

 Thus, the aggregated series is `[[1, 7], [2, 3], [3, 1]]`.

### Example 3
- **Input:** `series1 = [[1,5]], series2 = [[1000000000,2]]`
- **Output:** `[[1,7],[1000000000,2]]`
- **Explanation:** At timestamp 1, the next available value in `series2` is 2 at timestamp 1000000000. At timestamp 1000000000, there is no later timestamp in `series1`, so its value is 0. Only timestamps that appear in at least one of the two series are included.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Aggregate Two Time Series**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `series1 = [[1,3],[4,1]], series2 = [[2,2],[5,2]]`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `[[1,5],[2,3],[4,3],[5,2]]`.
4. **Verification:** Timestamp 
 `series1` 
 `series2` 
 `summedValue` 
 
 
 1 
 3 
 2 
 5 
 
 
 2 
 1 
 2 
 3 
 
 
 4 
 1 
 2 
 3 
 
 
 5 
 0 
 2 
 2 
 
 
 

 Thus, the aggregated series is `[[1, 5], [2, 3], [4, 3], [5, 2]]`.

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
var aggregateTimeSeries = function(series1, series2) {
    let i = 0;
    let j = 0;

    const n = series1.length;
    const m = series2.length;

    const result = [];

    while (i < n || j < m) {
        let timestamp;

        if (j >= m || (i < n && series1[i][0] < series2[j][0])) {
            timestamp = series1[i][0];
        } else if (i >= n || series2[j][0] < series1[i][0]) {
            timestamp = series2[j][0];
        } else {
            timestamp = series1[i][0];
        }

        const value1 = i < n ? series1[i][1] : 0;
        const value2 = j < m ? series2[j][1] : 0;

        result.push([timestamp, value1 + value2]);

        if (i < n && series1[i][0] === timestamp) {
            i++;
        }

        if (j < m && series2[j][0] === timestamp) {
            j++;
        }
    }

    return result;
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
- [121. Best Time to Buy and Sell Stock](../../0001-0500/0121-best-time-to-buy-and-sell-stock/)
- [122. Best Time to Buy and Sell Stock II](../../0001-0500/0122-best-time-to-buy-and-sell-stock-ii/)
- [123. Best Time to Buy and Sell Stock III](../../0001-0500/0123-best-time-to-buy-and-sell-stock-iii/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/aggregate-two-time-series/)
