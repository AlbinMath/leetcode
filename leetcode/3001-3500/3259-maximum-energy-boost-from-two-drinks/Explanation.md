# LeetCode 3259: Maximum Energy Boost From Two Drinks

**LeetCode Problem #3259 — Maximum Energy Boost From Two Drinks**
Solve LeetCode Maximum Energy Boost From Two Drinks using JavaScript and Heap. This solution finds the optimal result using Min/Max Heap Priority Selection in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Maximum Energy Boost From Two Drinks |
| LeetCode | #3259 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | Min/Max Heap Priority Selection |
| Data Structure | Heap / Priority Queue |
| Pattern | Heap |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given two integer arrays `energyDrinkA` and `energyDrinkB` of the same length `n` by a futuristic sports scientist. These arrays represent the energy boosts per hour provided by two different energy drinks, A and B, respectively.

You want to *maximize* your total energy boost by drinking one energy drink *per hour*. However, if you want to switch from consuming one energy drink to the other, you need to wait for *one hour* to cleanse your system (meaning you won't get any energy boost in that hour).

Return the **maximum** total energy boost you can gain in the next `n` hours.

**Note** that you can start consuming *either* of the two energy drinks.

## Constraints
- `n == energyDrinkA.length == energyDrinkB.length`
- `3 <= n <= 10^5`
- `1 <= energyDrinkA[i], energyDrinkB[i] <= 10^5`

## Examples
### Example 1
- **Input:** `energyDrinkA = [1,3,1], energyDrinkB = [3,1,1]`
- **Output:** `5`
- **Explanation:** To gain an energy boost of 5, drink only the energy drink A (or only B).

### Example 2
- **Input:** `energyDrinkA = [4,1,1], energyDrinkB = [1,1,3]`
- **Output:** `7`
- **Explanation:** To gain an energy boost of 7: 

 
 Drink the energy drink A for the first hour. 
 Switch to the energy drink B and we lose the energy boost of the second hour. 
 Gain the energy boost of the drink B in the third hour.

## Key Insight
Leverage **Heap** with **Heap / Priority Queue** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Maximum Energy Boost From Two Drinks**, we observe the problem requirements and utilize the **Greedy** technique. We iterate through the inputs using **Greedy Choice Strategy**, leveraging a **Array / Priority Queue** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array / Priority Queue**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `energyDrinkA = [1,3,1], energyDrinkB = [3,1,1]`.
2. **Processing Steps:** We apply **Min/Max Heap Priority Selection** using our **Heap / Priority Queue**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `5`.
4. **Verification:** To gain an energy boost of 5, drink only the energy drink A (or only B).

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(n) — Memory footprint corresponds to auxiliary storage for Heap / Priority Queue.

## Pattern
**Heap**

## Topics
- Heap
- Priority Queue
- Sorting

## Language
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var maxEnergyBoost = function(energyDrinkA, energyDrinkB) {
    const n = energyDrinkA.length;

    const dpA = new Array(n).fill(0);
    const dpB = new Array(n).fill(0);

    dpA[0] = energyDrinkA[0];
    dpB[0] = energyDrinkB[0];

    for (let i = 1; i < n; i++) {
        if (i === 1) {
            dpA[i] = dpA[i - 1] + energyDrinkA[i];
            dpB[i] = dpB[i - 1] + energyDrinkB[i];
        } else {
            dpA[i] = Math.max(
                dpA[i - 1],
                dpB[i - 2]
            ) + energyDrinkA[i];

            dpB[i] = Math.max(
                dpB[i - 1],
                dpA[i - 2]
            ) + energyDrinkB[i];
        }
    }

    return Math.max(dpA[n - 1], dpB[n - 1]);
};
```

## Why This Works
By utilizing **Heap**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [3147. Taking Maximum Energy From the Mystic Dungeon](../../3001-3500/3147-taking-maximum-energy-from-the-mystic-dungeon/)
- [421. Maximum XOR of Two Numbers in an Array](../../0001-0500/0421-maximum-xor-of-two-numbers-in-an-array/)
- [1031. Maximum Sum of Two Non-Overlapping Subarrays](../../1001-1500/1031-maximum-sum-of-two-non-overlapping-subarrays/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/maximum-energy-boost-from-two-drinks/)
