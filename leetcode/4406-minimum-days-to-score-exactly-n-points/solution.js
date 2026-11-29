
var minDays = function(n) {
    const dp = new Array(n + 1).fill(Infinity);
    dp[0] = 0;

    for (let k = 1; k * (k + 1) / 2 <= n; k++) {
        const points = k * (k + 1) / 2;
        const cost = k + 1;

        for (let s = points; s <= n; s++) {
            dp[s] = Math.min(
                dp[s],
                dp[s - points] + cost
            );
        }
    }

    return dp[n] - 1;
};

