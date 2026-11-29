# LeetCode 3021: Alice and Bob Playing Flower Game

**LeetCode Problem #3021 — Alice and Bob Playing Flower Game**
Solve LeetCode Alice and Bob Playing Flower Game using JavaScript and Math & Logic. This solution finds the optimal result using Mathematical Simulation & Modular Arithmetic in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Alice and Bob Playing Flower Game |
| LeetCode | #3021 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | Mathematical Simulation & Modular Arithmetic |
| Data Structure | Primitive Types |
| Pattern | Math & Logic |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
Alice and Bob are playing a turn-based game on a field, with two lanes of flowers between them. There are `x` flowers in the first lane between Alice and Bob, and `y` flowers in the second lane between them.

The game proceeds as follows:

Alice takes the first turn. 
 In each turn, a player must choose either one of the lane and pick one flower from that side. 
 At the end of the turn, if there are no flowers left at all in either lane, the **current** player captures their opponent and wins the game.

Given two integers, `n` and `m`, the task is to compute the number of possible pairs `(x, y)` that satisfy the conditions:

Alice must win the game according to the described rules. 
 The number of flowers `x` in the first lane must be in the range `[1,n]`. 
 The number of flowers `y` in the second lane must be in the range `[1,m]`.

Return *the number of possible pairs* `(x, y)` *that satisfy the conditions mentioned in the statement*.

## Constraints
- `1 <= n, m <= 10^5`

## Examples
### Example 1
- **Input:** `n = 3, m = 2`
- **Output:** `3`
- **Explanation:** The following pairs satisfy conditions described in the statement: (1,2), (3,2), (2,1).

### Example 2
- **Input:** `n = 1, m = 1`
- **Output:** `0`
- **Explanation:** No pairs satisfy the conditions described in the statement.

## Key Insight
Leverage **Math & Logic** with **Primitive Types** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Alice and Bob Playing Flower Game**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 3, m = 2`.
2. **Processing Steps:** We apply **Mathematical Simulation & Modular Arithmetic** using our **Primitive Types**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `3`.
4. **Verification:** The following pairs satisfy conditions described in the statement: (1,2), (3,2), (2,1).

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
var flowerGame = function(n, m) {
    const oddX = Math.ceil(n / 2);
    const evenX = Math.floor(n / 2);

    const oddY = Math.ceil(m / 2);
    const evenY = Math.floor(m / 2);

    return oddX * evenY + evenX * oddY;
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
- [2940. Find Building Where Alice and Bob Can Meet](../../2501-3000/2940-find-building-where-alice-and-bob-can-meet/)
- [3273. Minimum Amount of Damage Dealt to Bob](../../3001-3500/3273-minimum-amount-of-damage-dealt-to-bob/)
- [1042. Flower Planting With No Adjacent](../../1001-1500/1042-flower-planting-with-no-adjacent/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/alice-and-bob-playing-flower-game/)
