# LeetCode 3386: Button with Longest Push Time

**LeetCode Problem #3386 — Button with Longest Push Time**
Solve LeetCode Button with Longest Push Time using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Button with Longest Push Time |
| LeetCode | #3386 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a 2D array `events` which represents a sequence of events where a child pushes a series of buttons on a keyboard.

Each `events[i] = [index_i, time_i]` indicates that the button at index `index_i` was pressed at time `time_i`.

The array is **sorted** in increasing order of `time`. 
 The time taken to press a button is the difference in time between consecutive button presses. The time for the first button is simply the time at which it was pressed.

Return the `index` of the button that took the **longest** time to push. If multiple buttons have the same longest time, return the button with the **smallest** `index`.

## Constraints
- `1 <= events.length <= 1000`
- `events[i] == [index_i, time_i]`
- `1 <= index_i, time_i <= 10^5`
- The input is generated such that `events` is sorted in increasing order of `time_i`.

## Examples
### Example 1
- **Input:** `events = [[1,2],[2,5],[3,9],[1,15]]`
- **Output:** `1`
- **Explanation:** Button with index 1 is pressed at time 2. 
 Button with index 2 is pressed at time 5, so it took `5 - 2 = 3` units of time. 
 Button with index 3 is pressed at time 9, so it took `9 - 5 = 4` units of time. 
 Button with index 1 is pressed again at time 15, so it took `15 - 9 = 6` units of time.

### Example 2
- **Input:** `events = [[10,5],[1,7]]`
- **Output:** `10`
- **Explanation:** Button with index 10 is pressed at time 5. 
 Button with index 1 is pressed at time 7, so it took `7 - 5 = 2` units of time.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Button with Longest Push Time**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `events = [[1,2],[2,5],[3,9],[1,15]]`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `1`.
4. **Verification:** Button with index 1 is pressed at time 2. 
 Button with index 2 is pressed at time 5, so it took `5 - 2 = 3` units of time. 
 Button with index 3 is pressed at time 9, so it took `9 - 5 = 4` units of time. 
 Button with index 1 is pressed again at time 15, so it took `15 - 9 = 6` units of time.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Array.

## Pattern
**Array / General**

## Topics
- Array

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
class Solution:
    def buttonWithLongestTime(self, events: List[List[int]]) -> int:
        prev = 0
        best_time = 0
        best_idx = 0
        for idx, t in events:
            d = t - prev
            if d > best_time or (d == best_time and idx < best_idx):
                best_time = d
                best_idx = idx
            prev = t
        return best_idx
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
[View problem on LeetCode](https://leetcode.com/problems/button-with-longest-push-time/)
