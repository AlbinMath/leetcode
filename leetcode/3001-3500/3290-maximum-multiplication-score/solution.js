
var maxScore = function(a, b) {
    const dp = [-Infinity, -Infinity, -Infinity, -Infinity];

    for (const num of b) {
        for (let j = 3; j >= 1; j--) {
            dp[j] = Math.max(
                dp[j],
                dp[j - 1] + a[j] * num
            );
        }

        dp[0] = Math.max(dp[0], a[0] * num);
    }

    return dp[3];
};

