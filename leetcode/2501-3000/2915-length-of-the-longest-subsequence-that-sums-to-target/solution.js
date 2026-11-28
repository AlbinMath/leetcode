
var lengthOfLongestSubsequence = function(nums, target) {
    const dp = new Array(target + 1).fill(-Infinity);

    dp[0] = 0;

    for (const num of nums) {

        for (let sum = target; sum >= num; sum--) {

            if (dp[sum - num] !== -Infinity) {
                dp[sum] = Math.max(
                    dp[sum],
                    dp[sum - num] + 1
                );
            }
        }
    }

    return dp[target] === -Infinity ? -1 : dp[target];
};

