# LeetCode 2806: Account Balance After Rounded Purchase

**LeetCode Problem #2806 — Account Balance After Rounded Purchase**
Solve LeetCode Account Balance After Rounded Purchase using JavaScript and Binary Search. This solution finds the optimal result using Modified Binary Search in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Account Balance After Rounded Purchase |
| LeetCode | #2806 |
| Difficulty | Easy |
| Language | JavaScript |
| Algorithm | Modified Binary Search |
| Data Structure | Sorted Array |
| Pattern | Binary Search |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
Initially, you have a bank account balance of **100** dollars.

You are given an integer `purchaseAmount` representing the amount you will spend on a purchase in dollars, in other words, its price.

When making the purchase, first the `purchaseAmount` **is rounded to the nearest multiple of 10**. Let us call this value `roundedAmount`. Then, `roundedAmount` dollars are removed from your bank account.

Return an integer denoting your final bank account balance after this purchase.

**Notes:**

0 is considered to be a multiple of 10 in this problem. 
 When rounding, 5 is rounded upward (5 is rounded to 10, 15 is rounded to 20, 25 to 30, and so on).

## Constraints
- `0 <= purchaseAmount <= 100`

## Examples
### Example 1
- **Input:** `purchaseAmount = 9`
- **Output:** `90`
- **Explanation:** The nearest multiple of 10 to 9 is 10. So your account balance becomes 100 - 10 = 90.

### Example 2
- **Input:** `purchaseAmount = 15`
- **Output:** `80`
- **Explanation:** The nearest multiple of 10 to 15 is 20. So your account balance becomes 100 - 20 = 80.

### Example 3
- **Input:** `purchaseAmount = 10`
- **Output:** `90`
- **Explanation:** 10 is a multiple of 10 itself. So your account balance becomes 100 - 10 = 90.

## Key Insight
Exploit sorted ordering or monotonic properties to eliminate half of the search space at each step in $O(\log n)$ time.

## Approach
To solve **Account Balance After Rounded Purchase**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `purchaseAmount = 9`.
2. **Processing Steps:** We apply **Modified Binary Search** using our **Sorted Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `90`.
4. **Verification:** The nearest multiple of 10 to 9 is 10. So your account balance becomes 100 - 10 = 90.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Sorted Array.

## Pattern
**Binary Search**

## Topics
- Binary Search
- Divide and Conquer
- Search Space

## Language
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var accountBalanceAfterPurchase = function(purchaseAmount) {
    let roundedAmount = Math.round(purchaseAmount / 10) * 10;

    return 100 - roundedAmount;
};
```

## Why This Works
By utilizing **Binary Search**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Applying standard binary search without accounting for array rotation or duplicates.
2. Off-by-one errors when updating boundary pointers (`left = mid + 1` vs `right = mid - 1`).
3. Integer overflow during midpoint calculation (use `mid = left + (right - left) // 2`).

## Interview Notes
- **Tests:** Logarithmic search space reduction, boundary handling, and invariant preservation.
- **Follow-up:** How does performance change if the array contains duplicate elements?

## Related Problems
- [1382. Balance a Binary Search Tree](../../1001-1500/1382-balance-a-binary-search-tree/)
- [1541. Minimum Insertions to Balance a Parentheses String](../../1501-2000/1541-minimum-insertions-to-balance-a-parentheses-string/)
- [3634. Minimum Removals to Balance Array](../../3501-4000/3634-minimum-removals-to-balance-array/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/account-balance-after-rounded-purchase/)
