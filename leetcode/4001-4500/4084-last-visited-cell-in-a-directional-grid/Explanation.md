# LeetCode 4084: Last Visited Cell in a Directional Grid

**LeetCode Problem #4084 — Last Visited Cell in a Directional Grid**
Solve LeetCode Last Visited Cell in a Directional Grid using JavaScript and Tree & Graph. This solution finds the optimal result using Depth-First Search (DFS) / Breadth-First Search (BFS) in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Last Visited Cell in a Directional Grid |
| LeetCode | #4084 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | Depth-First Search (DFS) / Breadth-First Search (BFS) |
| Data Structure | Tree / Graph / Grid |
| Pattern | Tree & Graph |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an `m x n` matrix `grid` where each cell contains one of the following characters:

`'L'`: move one cell left. 
 `'R'`: move one cell right. 
 `'U'`: move one cell up. 
 `'D'`: move one cell down.

You start at cell `(0, 0)`, which is considered visited. At each step, move to the cell indicated by the character in your current cell.

The process **ends** if the indicated move would either leave the grid or enter a cell that has already been visited. In either case, the move is **not** made.

Return an integer array `[r, c]` representing the **row and column indices** of the **last visited cell**. The indices are **0-based**.

## Constraints
- `1 <= m == grid.length <= 10^5`
- `1 <= n == grid[i].length <= 10^5`
- `m * n <= 10^5`
- `grid[i][j]` is one of `'L'`, `'R'`, `'U'`, or `'D'`.

## Examples
### Example 1
- **Input:** `grid = [["R","D"],["U","L"]]`
- **Output:** `[1,0]`
- **Explanation:** Start at cell `(0, 0)`, which contains `'R'`, so move right to `(0, 1)`. 
 At cell `(0, 1)`, the character is `'D'`, so move down to `(1, 1)`. 
 At cell `(1, 1)`, the character is `'L'`, so move left to `(1, 0)`. 
 At cell `(1, 0)`, the character is `'U'`, which indicates moving to `(0, 0)`. However, `(0, 0)` has already been visited, so this move is not made. 
 Therefore, the process ends at the last visited cell `(1, 0)`, so the answer is `[1, 0]`.

### Example 2
- **Input:** `grid = [["R","R","R"]]`
- **Output:** `[0,2]`
- **Explanation:** Start at cell `(0, 0)`, which contains `'R'`, so move right to `(0, 1)`. 
 At cell `(0, 1)`, the character is `'R'`, so move right to `(0, 2)`. 
 At cell `(0, 2)`, the character is `'R'`, which indicates moving to `(0, 3)`. However, `(0, 3)` is outside the grid, so this move is not made. 
 Therefore, the process ends at the last visited cell `(0, 2)`, so the answer is `[0, 2]`.

## Key Insight
Leverage **Tree & Graph** with **Tree / Graph / Grid** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Last Visited Cell in a Directional Grid**, we observe the problem requirements and utilize the **Tree & Graph** technique. We conduct a structured Breadth-First Search (BFS) or Depth-First Search (DFS) traversal, tracking visited nodes to process connections without cycles.

## Algorithm
1. Initialize queue/stack with initial node.
2. Pop current node, visit adjacent neighbors, and push valid unvisited nodes.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `grid = [["R","D"],["U","L"]]`.
2. **Processing Steps:** We apply **Depth-First Search (DFS) / Breadth-First Search (BFS)** using our **Tree / Graph / Grid**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `[1,0]`.
4. **Verification:** Start at cell `(0, 0)`, which contains `'R'`, so move right to `(0, 1)`. 
 At cell `(0, 1)`, the character is `'D'`, so move down to `(1, 1)`. 
 At cell `(1, 1)`, the character is `'L'`, so move left to `(1, 0)`. 
 At cell `(1, 0)`, the character is `'U'`, which indicates moving to `(0, 0)`. However, `(0, 0)` has already been visited, so this move is not made. 
 Therefore, the process ends at the last visited cell `(1, 0)`, so the answer is `[1, 0]`.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(n) — Memory footprint corresponds to auxiliary storage for Tree / Graph / Grid.

## Pattern
**Tree & Graph**

## Topics
- Tree
- Graph
- DFS
- BFS

## Language
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var lastVisitedCell = function(grid) {
    const m = grid.length;
    const n = grid[0].length;
    const visited = new Uint8Array(m * n);

    let r = 0, c = 0;

    while (true) {
        visited[r * n + c] = 1;
        const dir = grid[r][c];
        let nr = r, nc = c;

        if (dir === 'L') nc--;
        else if (dir === 'R') nc++;
        else if (dir === 'U') nr--;
        else if (dir === 'D') nr++;

        if (nr < 0 || nr >= m || nc < 0 || nc >= n || visited[nr * n + nc]) {
            return [r, c];
        }

        r = nr;
        c = nc;
    }
};
```

## Why This Works
By utilizing **Tree & Graph**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [2577. Minimum Time to Visit a Cell In a Grid](../../2501-3000/2577-minimum-time-to-visit-a-cell-in-a-grid/)
- [2617. Minimum Number of Visited Cells in a Grid](../../2501-3000/2617-minimum-number-of-visited-cells-in-a-grid/)
- [2899. Last Visited Integers](../../2501-3000/2899-last-visited-integers/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/last-visited-cell-in-a-directional-grid/)
