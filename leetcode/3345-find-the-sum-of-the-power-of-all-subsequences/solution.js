
var sumOfPower = function(nums, k) {
    const MOD = 1000000007;

    const dp = new Array(k + 1).fill(0);

    dp[0] = 1;

    for (const num of nums) {
        for (let sum = k; sum >= 0; sum--) {

            dp[sum] = (2 * dp[sum]) % MOD;

            if (sum >= num) {
                dp[sum] = (dp[sum] + dp[sum - num]) % MOD;
            }
        }
    }

    return dp[k];
};

