# LeetCode 3986: Number of Elapsed Seconds Between Two Times

**LeetCode Problem #3986 — Number of Elapsed Seconds Between Two Times**
Solve LeetCode Number of Elapsed Seconds Between Two Times using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Number of Elapsed Seconds Between Two Times |
| LeetCode | #3986 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given two valid times `startTime` and `endTime`, each represented as a string in the format `"HH:MM:SS"`.

Return the number of seconds that have elapsed from `startTime` to `endTime`.

## Constraints
- `startTime.length == 8`
- `endTime.length == 8`
- `startTime` and `endTime` are valid times in the format `"HH:MM:SS"`
- `00 <= HH <= 23`
- `00 <= MM <= 59`
- `00 <= SS <= 59`
- `endTime` is not earlier than `startTime`

## Examples
### Example 1
- **Input:** `startTime = "01:00:00", endTime = "01:00:25"`
- **Output:** `25`
- **Explanation:** `endTime` is 25 seconds ahead of `startTime`.

### Example 2
- **Input:** `startTime = "12:34:56", endTime = "13:00:00"`
- **Output:** `1504`
- **Explanation:** `endTime` is 25 minutes and 4 seconds ahead of `startTime`, which equals 1504 seconds.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Number of Elapsed Seconds Between Two Times**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `startTime = "01:00:00", endTime = "01:00:25"`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `25`.
4. **Verification:** `endTime` is 25 seconds ahead of `startTime`.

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
    def secondsBetweenTimes(self, startTime: str, endTime: str) -> int:
        def to_sec(t):
            h, m, s = map(int, t.split(':'))
            return h * 3600 + m * 60 + s

        return to_sec(endTime) - to_sec(startTime)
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
- [1360. Number of Days Between Two Dates](../../1001-1500/1360-number-of-days-between-two-dates/)
- [3296. Minimum Number of Seconds to Make Mountain Height Zero](../../3001-3500/3296-minimum-number-of-seconds-to-make-mountain-height-zero/)
- [1347. Minimum Number of Steps to Make Two Strings Anagram](../../1001-1500/1347-minimum-number-of-steps-to-make-two-strings-anagram/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/number-of-elapsed-seconds-between-two-times/)
