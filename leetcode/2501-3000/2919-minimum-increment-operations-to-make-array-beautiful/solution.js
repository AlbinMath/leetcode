
var minIncrementOperations = function(nums, k) {
    let dp = [0, Infinity, Infinity];

    for (const num of nums) {
        const cost = Math.max(0, k - num);

        const newDp = [
            Math.min(...dp) + cost,
            dp[0],
            dp[1]
        ];

        dp = newDp;
    }

    return Math.min(...dp);
};

