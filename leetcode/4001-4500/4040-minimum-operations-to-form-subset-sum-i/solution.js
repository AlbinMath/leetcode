
var minOperations = function(nums, sum) {
    const INF = 1e9;
    const dp = new Array(sum + 1).fill(INF);
    dp[0] = 0;

    for (const num of nums) {
        const reachable = new Map();

        let x = num;
        let cost = 0;

        while (x > 0) {
            if (x <= sum) {
                reachable.set(x, cost);
            }

            x = Math.floor(x / 2);
            cost++;
        }

        x = num;
        cost = 0;

        while (x <= sum) {
            if (!reachable.has(x) || reachable.get(x) > cost) {
                reachable.set(x, cost);
            }

            x *= 2;
            cost++;
        }

        for (let s = sum; s >= 1; s--) {
            for (const [value, operations] of reachable) {
                if (value <= s && dp[s - value] !== INF) {
                    dp[s] = Math.min(
                        dp[s],
                        dp[s - value] + operations
                    );
                }
            }
        }
    }

    return dp[sum] === INF ? -1 : dp[sum];
};

