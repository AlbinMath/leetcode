# LeetCode 3092: Most Frequent IDs

**LeetCode Problem #3092 — Most Frequent IDs**
Solve LeetCode Most Frequent IDs using JavaScript and Hash Map. This solution finds the optimal result using Complement Lookup / Hash Table Frequency in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Most Frequent IDs |
| LeetCode | #3092 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | Complement Lookup / Hash Table Frequency |
| Data Structure | Dictionary / Hash Map |
| Pattern | Hash Map |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
The problem involves tracking the frequency of IDs in a collection that changes over time. You have two integer arrays, `nums` and `freq`, of equal length `n`. Each element in `nums` represents an ID, and the corresponding element in `freq` indicates how many times that ID should be added to or removed from the collection at each step.

**Addition of IDs:** If `freq[i]` is positive, it means `freq[i]` IDs with the value `nums[i]` are added to the collection at step `i`. 
 **Removal of IDs:** If `freq[i]` is negative, it means `-freq[i]` IDs with the value `nums[i]` are removed from the collection at step `i`.

Return an array `ans` of length `n`, where `ans[i]` represents the **count** of the *most frequent ID* in the collection after the `i^th` step. If the collection is empty at any step, `ans[i]` should be 0 for that step.

## Constraints
- `1 <= nums.length == freq.length <= 10^5`
- `1 <= nums[i] <= 10^5`
- `-10^5 <= freq[i] <= 10^5`
- `freq[i] != 0`
- The input is generated such that the occurrences of an ID will not be negative in any step.

## Examples
### Example 1
- **Input:** `nums = [2,3,2,1], freq = [3,2,-3,1]`
- **Output:** `[3,3,2,2]`
- **Explanation:** After step 0, we have 3 IDs with the value of 2. So `ans[0] = 3`. 
After step 1, we have 3 IDs with the value of 2 and 2 IDs with the value of 3. So `ans[1] = 3`. 
After step 2, we have 2 IDs with the value of 3. So `ans[2] = 2`. 
After step 3, we have 2 IDs with the value of 3 and 1 ID with the value of 1. So `ans[3] = 2`.

### Example 2
- **Input:** `nums = [5,5,3], freq = [2,-2,1]`
- **Output:** `[2,0,1]`
- **Explanation:** After step 0, we have 2 IDs with the value of 5. So `ans[0] = 2`. 
After step 1, there are no IDs. So `ans[1] = 0`. 
After step 2, we have 1 ID with the value of 3. So `ans[2] = 1`.

## Key Insight
Store previously seen elements or their frequencies in a hash map to achieve instant $O(1)$ lookup rather than nested $O(n^2)$ iterations.

## Approach
To solve **Most Frequent IDs**, we observe the problem requirements and utilize the **Hash Map** technique. By maintaining a **Dictionary / Hash Map**, we can store elements and their corresponding indices or frequencies. This allows us to look up complements or past values in $O(1)$ time instead of scanning through nested iterations.

## Algorithm
1. Initialize a **Dictionary / Hash Map** to record observed values and indices.
2. Iterate through elements, querying the hash map for complementary conditions.
3. Insert the current element into the hash map if no match is found.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [2,3,2,1], freq = [3,2,-3,1]`.
2. **Processing Steps:** We apply **Complement Lookup / Hash Table Frequency** using our **Dictionary / Hash Map**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `[3,3,2,2]`.
4. **Verification:** After step 0, we have 3 IDs with the value of 2. So `ans[0] = 3`. 
After step 1, we have 3 IDs with the value of 2 and 2 IDs with the value of 3. So `ans[1] = 3`. 
After step 2, we have 2 IDs with the value of 3. So `ans[2] = 2`. 
After step 3, we have 2 IDs with the value of 3 and 1 ID with the value of 1. So `ans[3] = 2`.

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
var mostFrequentIDs = function(nums, freq) {
    const n = nums.length;

    const map = new Map();
    const heap = [];
    const ans = [];

    function push(count, id) {
        heap.push([count, id]);

        let i = heap.length - 1;

        while (i > 0) {
            const parent = Math.floor((i - 1) / 2);

            if (heap[parent][0] >= heap[i][0]) break;

            [heap[parent], heap[i]] = [heap[i], heap[parent]];

            i = parent;
        }
    }

    function pop() {
        const top = heap[0];
        const last = heap.pop();

        if (heap.length > 0) {
            heap[0] = last;

            let i = 0;

            while (true) {
                let largest = i;
                const left = 2 * i + 1;
                const right = 2 * i + 2;

                if (
                    left < heap.length &&
                    heap[left][0] > heap[largest][0]
                ) {
                    largest = left;
                }

                if (
                    right < heap.length &&
                    heap[right][0] > heap[largest][0]
                ) {
                    largest = right;
                }

                if (largest === i) break;

                [heap[i], heap[largest]] =
                    [heap[largest], heap[i]];

                i = largest;
            }
        }

        return top;
    }

    for (let i = 0; i < n; i++) {
        const id = nums[i];
        const change = freq[i];

        const newCount = (map.get(id) || 0) + change;

        if (newCount === 0) {
            map.delete(id);
        } else {
            map.set(id, newCount);

            push(newCount, id);
        }

        while (heap.length > 0) {
            const [count, topId] = heap[0];

            if (map.get(topId) === count) {
                break;
            }

            pop();
        }

        ans.push(heap.length > 0 ? heap[0][0] : 0);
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
- [508. Most Frequent Subtree Sum](../../0501-1000/0508-most-frequent-subtree-sum/)
- [1838. Frequency of the Most Frequent Element](../../1501-2000/1838-frequency-of-the-most-frequent-element/)
- [2190. Most Frequent Number Following Key In an Array](../../2001-2500/2190-most-frequent-number-following-key-in-an-array/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/most-frequent-ids/)
