# LeetCode 3289: The Two Sneaky Numbers of Digitville

**LeetCode Problem #3289 — The Two Sneaky Numbers of Digitville**
Solve LeetCode The Two Sneaky Numbers of Digitville using JavaScript and Math & Logic. This solution finds the optimal result using Mathematical Simulation & Modular Arithmetic in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | The Two Sneaky Numbers of Digitville |
| LeetCode | #3289 |
| Difficulty | Easy |
| Language | JavaScript |
| Algorithm | Mathematical Simulation & Modular Arithmetic |
| Data Structure | Primitive Types |
| Pattern | Math & Logic |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
In the town of Digitville, there was a list of numbers called `nums` containing integers from `0` to `n - 1`. Each number was supposed to appear **exactly once** in the list, however, **two** mischievous numbers sneaked in an *additional time*, making the list longer than usual.

As the town detective, your task is to find these two sneaky numbers. Return an array of size **two** containing the two numbers (in *any order*), so peace can return to Digitville.

## Constraints
- `2 <= n <= 100`
- `nums.length == n + 2`
- 0 <= nums[i] < n

## Examples
### Example 1
- **Input:** `nums = [0,1,1,0]`
- **Output:** `[0,1]`
- **Explanation:** The numbers 0 and 1 each appear twice in the array.

### Example 2
- **Input:** `nums = [0,3,2,1,3,2]`
- **Output:** `[2,3]`
- **Explanation:** The numbers 2 and 3 each appear twice in the array.

### Example 3
- **Input:** `nums = [7,1,5,4,3,4,6,0,9,5,8,2]`
- **Output:** `[4,5]`
- **Explanation:** The numbers 4 and 5 each appear twice in the array.

## Key Insight
Leverage **Math & Logic** with **Primitive Types** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **The Two Sneaky Numbers of Digitville**, we observe the problem requirements and utilize the **Math & Logic** technique. We iterate through the inputs using **Mathematical Simulation & Modular Arithmetic**, leveraging a **Primitive Types** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Primitive Types**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [0,1,1,0]`.
2. **Processing Steps:** We apply **Mathematical Simulation & Modular Arithmetic** using our **Primitive Types**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `[0,1]`.
4. **Verification:** The numbers 0 and 1 each appear twice in the array.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Primitive Types.

## Pattern
**Math & Logic**

## Topics
- Math
- Simulation

## Language
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var getSneakyNumbers = function(nums) {
    const seen = new Set();
    const result = [];

    for (const num of nums) {
        if (seen.has(num)) {
            result.push(num);
        } else {
            seen.add(num);
        }
    }

    return result;
};
```

## Why This Works
By utilizing **Math & Logic**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [2. Add Two Numbers](../../0001-0500/0002-add-two-numbers/)
- [421. Maximum XOR of Two Numbers in an Array](../../0001-0500/0421-maximum-xor-of-two-numbers-in-an-array/)
- [445. Add Two Numbers II](../../0001-0500/0445-add-two-numbers-ii/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/the-two-sneaky-numbers-of-digitville/)
