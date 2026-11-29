
var minOperations = function(nums, sum) {
    const INF = 1e9;
    const dp = new Array(sum + 1).fill(INF);
    dp[0] = 0;

    for (const num of nums) {
        const reachable = new Map();

        let x = num;
        let divCost = 0;

        while (x > 0) {
            let y = x;
            let mulCost = 0;

            while (y <= sum) {
                const cost = divCost + mulCost;

                if (!reachable.has(y) || reachable.get(y) > cost) {
                    reachable.set(y, cost);
                }

                y *= 2;
                mulCost++;
            }

            x = Math.floor(x / 2);
            divCost++;
        }

        for (let s = sum; s >= 1; s--) {
            for (const [value, cost] of reachable) {
                if (value <= s && dp[s - value] !== INF) {
                    dp[s] = Math.min(
                        dp[s],
                        dp[s - value] + cost
                    );
                }
            }
        }
    }

    return dp[sum] === INF ? -1 : dp[sum];
};

