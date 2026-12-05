# LeetCode 3320: Count The Number of Winning Sequences

**LeetCode Problem #3320 — Count The Number of Winning Sequences**
Solve LeetCode Count The Number of Winning Sequences using JavaScript and Dynamic Programming. This solution finds the optimal result using Memoization & State Transition in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count The Number of Winning Sequences |
| LeetCode | #3320 |
| Difficulty | Hard |
| Language | JavaScript |
| Algorithm | Memoization & State Transition |
| Data Structure | DP Table / Array |
| Pattern | Dynamic Programming |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
Alice and Bob are playing a fantasy battle game consisting of `n` rounds where they summon one of three magical creatures each round: a Fire Dragon, a Water Serpent, or an Earth Golem. In each round, players **simultaneously** summon their creature and are awarded points as follows:

If one player summons a Fire Dragon and the other summons an Earth Golem, the player who summoned the **Fire Dragon** is awarded a point. 
 If one player summons a Water Serpent and the other summons a Fire Dragon, the player who summoned the **Water Serpent** is awarded a point. 
 If one player summons an Earth Golem and the other summons a Water Serpent, the player who summoned the **Earth Golem** is awarded a point. 
 If both players summon the same creature, no player is awarded a point.

You are given a string `s` consisting of `n` characters `'F'`, `'W'`, and `'E'`, representing the sequence of creatures Alice will summon in each round:

If `s[i] == 'F'`, Alice summons a Fire Dragon. 
 If `s[i] == 'W'`, Alice summons a Water Serpent. 
 If `s[i] == 'E'`, Alice summons an Earth Golem.

Bob&rsquo;s sequence of moves is unknown, but it is guaranteed that Bob will never summon the same creature in two consecutive rounds. Bob *beats* Alice if the total number of points awarded to Bob after `n` rounds is **strictly greater** than the points awarded to Alice.

Return the number of distinct sequences Bob can use to beat Alice.

Since the answer may be very large, return it **modulo** `10^9 + 7`.

## Constraints
- `1 <= s.length <= 1000`
- `s[i]` is one of `'F'`, `'W'`, or `'E'`.

## Examples
### Example 1
- **Input:** `s = "FFF"`
- **Output:** `3`
- **Explanation:** Bob can beat Alice by making one of the following sequences of moves: `"WFW"`, `"FWF"`, or `"WEW"`. Note that other winning sequences like `"WWE"` or `"EWW"` are invalid since Bob cannot make the same move twice in a row.

### Example 2
- **Input:** `s = "FWEFW"`
- **Output:** `18`
- **Explanation:** Bob can beat Alice by making one of the following sequences of moves: `"FWFWF"`, `"FWFWE"`, `"FWEFE"`, `"FWEWE"`, `"FEFWF"`, `"FEFWE"`, `"FEFEW"`, `"FEWFE"`, `"WFEFE"`, `"WFEWE"`, `"WEFWF"`, `"WEFWE"`, `"WEFEF"`, `"WEFEW"`, `"WEWFW"`, `"WEWFE"`, `"EWFWE"`, or `"EWEWE"`.

## Key Insight
Break down the main problem into overlapping subproblems, storing optimal intermediate states in a DP table or memoization array to avoid re-computation.

## Approach
To solve **Count The Number of Winning Sequences**, we observe the problem requirements and utilize the **Array / General** technique. We decompose the problem into overlapping subproblems using a **Array**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s = "FFF"`.
2. **Processing Steps:** We apply **Memoization & State Transition** using our **DP Table / Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `3`.
4. **Verification:** Bob can beat Alice by making one of the following sequences of moves: `"WFW"`, `"FWF"`, or `"WEW"`. Note that other winning sequences like `"WWE"` or `"EWW"` are invalid since Bob cannot make the same move twice in a row.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(n) — Memory footprint corresponds to auxiliary storage for DP Table / Array.

## Pattern
**Dynamic Programming**

## Topics
- Dynamic Programming
- Memoization
- State Transition

## Language
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var countWinningSequences = function(s) {
    const MOD = 1000000007;
    const n = s.length;

    const moves = {
        'F': 0,
        'W': 1,
        'E': 2
    };

    function getScore(bob, alice) {
        if (bob === alice) return 0;

        return (bob - alice + 3) % 3 === 1 ? 1 : -1;
    }

    let dp = Array.from(
        { length: 3 },
        () => new Int32Array(2 * n + 1)
    );

    const aliceFirst = moves[s[0]];

    for (let bob = 0; bob < 3; bob++) {
        const diff = getScore(bob, aliceFirst);
        dp[bob][diff + n] = 1;
    }

    for (let i = 1; i < n; i++) {
        const next = Array.from(
            { length: 3 },
            () => new Int32Array(2 * n + 1)
        );

        const alice = moves[s[i]];

        for (let last = 0; last < 3; last++) {
            for (let diff = -i; diff <= i; diff++) {
                const count = dp[last][diff + n];

                if (count === 0) continue;

                for (let curr = 0; curr < 3; curr++) {
                    if (curr === last) continue;

                    const change = getScore(curr, alice);
                    const newDiff = diff + change;

                    const index = newDiff + n;

                    next[curr][index] =
                        (next[curr][index] + count) % MOD;
                }
            }
        }

        dp = next;
    }

    let answer = 0;

    for (let move = 0; move < 3; move++) {
        for (let diff = 1; diff <= n; diff++) {
            answer = (answer + dp[move][diff + n]) % MOD;
        }
    }

    return answer;
};
```

## Why This Works
By utilizing **Dynamic Programming**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Incorrect base case initialization.
2. Flawed state transition equation.
3. Storing unnecessary state leading to Memory Limit Exceeded (MLE).

## Interview Notes
- **Tests:** Subproblem decomposition, state transition logic, and space optimization.
- **Follow-up:** Can space complexity be reduced from $O(n^2)$ to $O(n)$ or $O(1)$?

## Related Problems
- [2954. Count the Number of Infection Sequences](../../2501-3000/2954-count-the-number-of-infection-sequences/)
- [3238. Find the Number of Winning Players](../../3001-3500/3238-find-the-number-of-winning-players/)
- [1248. Count Number of Nice Subarrays](../../1001-1500/1248-count-number-of-nice-subarrays/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-the-number-of-winning-sequences/)
