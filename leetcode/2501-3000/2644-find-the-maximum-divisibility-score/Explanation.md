# LeetCode 2644: Find the Maximum Divisibility Score

**LeetCode Problem #2644 — Find the Maximum Divisibility Score**
Solve LeetCode Find the Maximum Divisibility Score using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Find the Maximum Divisibility Score |
| LeetCode | #2644 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given two integer arrays `nums` and `divisors`.

The **divisibility score** of `divisors[i]` is the number of indices `j` such that `nums[j]` is divisible by `divisors[i]`.

Return the integer `divisors[i]` with the **maximum** divisibility score. If multiple integers have the maximum score, return the smallest one.

## Constraints
- `1 <= nums.length, divisors.length <= 1000`
- `1 <= nums[i], divisors[i] <= 10^9`

## Examples
### Example 1
- **Input:** `nums = [2,9,15,50], divisors = [5,3,7,2]`
- **Output:** `2`
- **Explanation:** The divisibility score of `divisors[0]` is 2 since `nums[2]` and `nums[3]` are divisible by 5. 

 The divisibility score of `divisors[1]` is 2 since `nums[1]` and `nums[2]` are divisible by 3. 

 The divisibility score of `divisors[2]` is 0 since none of the numbers in `nums` is divisible by 7. 

 The divisibility score of `divisors[3]` is 2 since `nums[0]` and `nums[3]` are divisible by 2. 

 As `divisors[0]`, `divisors[1]`, and `divisors[3]` have the same divisibility score, we return the smaller one which is `divisors[3]`.

### Example 2
- **Input:** `nums = [4,7,9,3,9], divisors = [5,2,3]`
- **Output:** `3`
- **Explanation:** The divisibility score of `divisors[0]` is 0 since none of numbers in `nums` is divisible by 5. 

 The divisibility score of `divisors[1]` is 1 since only `nums[0]` is divisible by 2. 

 The divisibility score of `divisors[2]` is 3 since `nums[2]`, `nums[3]` and `nums[4]` are divisible by 3.

### Example 3
- **Input:** `nums = [20,14,21,10], divisors = [10,16,20]`
- **Output:** `10`
- **Explanation:** The divisibility score of `divisors[0]` is 2 since `nums[0]` and `nums[3]` are divisible by 10. 

 The divisibility score of `divisors[1]` is 0 since none of the numbers in `nums` is divisible by 16. 

 The divisibility score of `divisors[2]` is 1 since `nums[0]` is divisible by 20.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Find the Maximum Divisibility Score**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [2,9,15,50], divisors = [5,3,7,2]`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `2`.
4. **Verification:** The divisibility score of `divisors[0]` is 2 since `nums[2]` and `nums[3]` are divisible by 5. 

 The divisibility score of `divisors[1]` is 2 since `nums[1]` and `nums[2]` are divisible by 3. 

 The divisibility score of `divisors[2]` is 0 since none of the numbers in `nums` is divisible by 7. 

 The divisibility score of `divisors[3]` is 2 since `nums[0]` and `nums[3]` are divisible by 2. 

 As `divisors[0]`, `divisors[1]`, and `divisors[3]` have the same divisibility score, we return the smaller one which is `divisors[3]`.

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
    def maxDivScore(self, nums: List[int], divisors: List[int]) -> int:
        return max(divisors, key=lambda d: (sum(x % d == 0 for x in nums), -d))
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
- [3334. Find the Maximum Factor Score of Array](../../3001-3500/3334-find-the-maximum-factor-score-of-array/)
- [1420. Build Array Where You Can Find The Maximum Exactly K Comparisons](../../1001-1500/1420-build-array-where-you-can-find-the-maximum-exactly-k-comparisons/)
- [2058. Find the Minimum and Maximum Number of Nodes Between Critical Points](../../2001-2500/2058-find-the-minimum-and-maximum-number-of-nodes-between-critical-points/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/find-the-maximum-divisibility-score/)
