# LeetCode 2446: Determine if Two Events Have Conflict

**LeetCode Problem #2446 — Determine if Two Events Have Conflict**
Solve LeetCode Determine if Two Events Have Conflict using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Determine if Two Events Have Conflict |
| LeetCode | #2446 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given two arrays of strings that represent two inclusive events that happened **on the same day**, `event1` and `event2`, where:

`event1 = [startTime_1, endTime_1]` and 
 `event2 = [startTime_2, endTime_2]`.

Event times are valid 24 hours format in the form of `HH:MM`.

A **conflict** happens when two events have some non-empty intersection (i.e., some moment is common to both events).

Return `true`* if there is a conflict between two events. Otherwise, return *`false`.

## Constraints
- `event1.length == event2.length == 2`
- `event1[i].length == event2[i].length == 5`
- `startTime_1 <= endTime_1`
- `startTime_2 <= endTime_2`
- All the event times follow the `HH:MM` format.

## Examples
### Example 1
- **Input:** `event1 = ["01:15","02:00"], event2 = ["02:00","03:00"]`
- **Output:** `true`
- **Explanation:** The two events intersect at time 2:00.

### Example 2
- **Input:** `event1 = ["01:00","02:00"], event2 = ["01:20","03:00"]`
- **Output:** `true`
- **Explanation:** The two events intersect starting from 01:20 to 02:00.

### Example 3
- **Input:** `event1 = ["10:00","11:00"], event2 = ["14:00","15:00"]`
- **Output:** `false`
- **Explanation:** The two events do not intersect.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Determine if Two Events Have Conflict**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `event1 = ["01:15","02:00"], event2 = ["02:00","03:00"]`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `true`.
4. **Verification:** The two events intersect at time 2:00.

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
    def haveConflict(self, event1: List[str], event2: List[str]) -> bool:
        return event1[0] <= event2[1] and event2[0] <= event1[1]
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
- [3274. Check if Two Chessboard Squares Have the Same Color](../../3001-3500/3274-check-if-two-chessboard-squares-have-the-same-color/)
- [1657. Determine if Two Strings Are Close](../../1501-2000/1657-determine-if-two-strings-are-close/)
- [1941. Check if All Characters Have Equal Number of Occurrences](../../1501-2000/1941-check-if-all-characters-have-equal-number-of-occurrences/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/determine-if-two-events-have-conflict/)
