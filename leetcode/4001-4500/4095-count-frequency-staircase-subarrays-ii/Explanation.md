# LeetCode 4095: Count Frequency Staircase Subarrays II

**LeetCode Problem #4095 — Count Frequency Staircase Subarrays II**
Solve LeetCode Count Frequency Staircase Subarrays II using JavaScript and Hash Map. This solution finds the optimal result using Complement Lookup / Hash Table Frequency in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count Frequency Staircase Subarrays II |
| LeetCode | #4095 |
| Difficulty | Hard |
| Language | JavaScript |
| Algorithm | Complement Lookup / Hash Table Frequency |
| Data Structure | Dictionary / Hash Map |
| Pattern | Hash Map |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an integer array `nums`.

Consider the **distinct** values of a ** subarray ** in the order in which they first appear.

If there are `k` distinct values, the subarray is called a **frequency staircase** if the first distinct value occurs **exactly once**, the second distinct value occurs **exactly twice**, and so on, with the `k^th` distinct value occurring **exactly** `k` times.

Equivalently, the frequencies of the distinct values, in the order of their first occurrence, must be exactly `1, 2, 3, ..., k`.

Return the **number** of frequency staircase subarrays in `nums`.

## Constraints
- `1 <= nums.length <= 5 * 10^4`
- `1 <= nums[i] <= 10^5`

## Examples
### Example 1
- **Input:** `nums = [5,8,8,2,2,2]`
- **Output:** `9`
- **Explanation:** Every single-element subarray has frequencies `[1]`, and there are 6 of them. 3 longer subarrays also qualify: 

 
 
 
 Subarray 
 Values by first appearance 
 Frequencies 
 
 
 
 
 `nums[0...2] = [5, 8, 8]` 
 5, then 8 
 [1, 2] 
 
 
 `nums[2...4] = [8, 2, 2]` 
 8, then 2 
 [1, 2] 
 
 
 `nums[0...5] = [5, 8, 8, 2, 2, 2]` 
 5, then 8, then 2 
 [1, 2, 3] 
 
 
 

 So the answer is `6 + 3 = 9`.

### Example 2
- **Input:** `nums = [6,6,9,9]`
- **Output:** `5`
- **Explanation:** Every single-element subarray has frequencies `[1]`, and there are 4 of them. 1 longer subarray also qualifies: 

 
 
 
 Subarray 
 Values by first appearance 
 Frequencies 
 
 
 
 
 `nums[1...3] = [6, 9, 9]` 
 6, then 9 
 [1, 2] 
 
 
 

 So the answer is `4 + 1 = 5`.

### Example 3
- **Input:** `nums = [2,3,4,4,3,4]`
- **Output:** `8`
- **Explanation:** Every single-element subarray has frequencies `[1]`, and there are 6 of them. 2 longer subarrays also qualify: 

 
 
 
 Subarray 
 Values by first appearance 
 Frequencies 
 
 
 
 
 `nums[1...3] = [3, 4, 4]` 
 3, then 4 
 [1, 2] 
 
 
 `nums[0...5] = [2, 3, 4, 4, 3, 4]` 
 2, then 3, then 4 
 [1, 2, 3] 
 
 
 

 So the answer is `6 + 2 = 8`.

## Key Insight
Store previously seen elements or their frequencies in a hash map to achieve instant $O(1)$ lookup rather than nested $O(n^2)$ iterations.

## Approach
To solve **Count Frequency Staircase Subarrays II**, we observe the problem requirements and utilize the **Hash Map** technique. By maintaining a **Dictionary / Hash Map**, we can store elements and their corresponding indices or frequencies. This allows us to look up complements or past values in $O(1)$ time instead of scanning through nested iterations.

## Algorithm
1. Initialize a **Dictionary / Hash Map** to record observed values and indices.
2. Iterate through elements, querying the hash map for complementary conditions.
3. Insert the current element into the hash map if no match is found.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [5,8,8,2,2,2]`.
2. **Processing Steps:** We apply **Complement Lookup / Hash Table Frequency** using our **Dictionary / Hash Map**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `9`.
4. **Verification:** Every single-element subarray has frequencies `[1]`, and there are 6 of them. 3 longer subarrays also qualify: 

 
 
 
 Subarray 
 Values by first appearance 
 Frequencies 
 
 
 
 
 `nums[0...2] = [5, 8, 8]` 
 5, then 8 
 [1, 2] 
 
 
 `nums[2...4] = [8, 2, 2]` 
 8, then 2 
 [1, 2] 
 
 
 `nums[0...5] = [5, 8, 8, 2, 2, 2]` 
 5, then 8, then 2 
 [1, 2, 3] 
 
 
 

 So the answer is `6 + 3 = 9`.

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
var countStaircase = function(nums) {
    const n = nums.length;
    const uniqueVals = Array.from(new Set(nums)).sort((a, b) => a - b);
    const d = uniqueVals.length;
    const valToId = new Map();
    for (let i = 0; i < d; i++) {
        valToId.set(uniqueVals[i], i);
    }
    
    const arr = new Int32Array(n);
    for (let i = 0; i < n; i++) {
        arr[i] = valToId.get(nums[i]);
    }
    
    const nextOcc = new Int32Array(n);
    const lastSeen = new Int32Array(d).fill(-1);
    for (let i = n - 1; i >= 0; i--) {
        const v = arr[i];
        const nxt = lastSeen[v];
        nextOcc[i] = nxt !== -1 ? nxt : n;
        lastSeen[v] = i;
    }
    
    const maxK = Math.min(d, Math.floor((Math.sqrt(1 + 8 * n) - 1) / 2));
    
    const freq = new Int32Array(d);
    const firstPos = new Int32Array(d).fill(-1);
    
    let ans = n; // k = 1: all single-element subarrays are valid
    
    const checkOrder = (l, r) => {
        let expectedFreq = 1;
        let idx = l;
        const totalLen = r - l + 1;
        while (idx <= r) {
            const v = arr[idx];
            if (firstPos[v] === idx) {
                if (freq[v] !== expectedFreq) return false;
                expectedFreq++;
                if ((expectedFreq * (expectedFreq - 1)) / 2 === totalLen) {
                    return true;
                }
            }
            idx++;
        }
        return true;
    };
    
    for (let k = 2; k <= maxK; k++) {
        const w = (k * (k + 1)) / 2;
        const targetSq = (k * (k + 1) * (2 * k + 1)) / 6;
        const targetCube = w * w;
        
        let distinct = 0;
        let sumSq = 0;
        let sumCube = 0;
        
        for (let r = 0; r < w; r++) {
            const v = arr[r];
            const c = freq[v];
            if (c === 0) {
                distinct++;
                firstPos[v] = r;
            }
            sumSq += 2 * c + 1;
            sumCube += 3 * c * (c + 1) + 1;
            freq[v] = c + 1;
        }
        
        if (distinct === k && sumSq === targetSq && sumCube === targetCube) {
            if (checkOrder(0, w - 1)) ans++;
        }
        
        for (let r = w; r < n; r++) {
            const l = r - w;
            
            const vl = arr[l];
            let c = freq[vl];
            sumSq -= 2 * c - 1;
            sumCube -= 3 * c * (c - 1) + 1;
            c--;
            freq[vl] = c;
            if (c === 0) {
                distinct--;
                firstPos[vl] = -1;
            } else {
                firstPos[vl] = nextOcc[l];
            }
            
            // 2. Add arr[r]
            const vr = arr[r];
            c = freq[vr];
            if (c === 0) {
                distinct++;
                firstPos[vr] = r;
            }
            sumSq += 2 * c + 1;
            sumCube += 3 * c * (c + 1) + 1;
            freq[vr] = c + 1;
            
            if (distinct === k && sumSq === targetSq && sumCube === targetCube) {
                if (checkOrder(l + 1, r)) ans++;
            }
        }
        
        for (let i = n - w; i < n; i++) {
            const v = arr[i];
            freq[v] = 0;
            firstPos[v] = -1;
        }
    }
    
    return ans;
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
- [4094. Count Frequency Staircase Subarrays I](../../4001-4500/4094-count-frequency-staircase-subarrays-i/)
- [3005. Count Elements With Maximum Frequency](../../3001-3500/3005-count-elements-with-maximum-frequency/)
- [3212. Count Submatrices With Equal Frequency of X and Y](../../3001-3500/3212-count-submatrices-with-equal-frequency-of-x-and-y/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-frequency-staircase-subarrays-ii/)
