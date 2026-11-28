
var maximumLength = function(nums, k) {
    const dp = Array.from(
        { length: k },
        () => new Array(k).fill(0)
    );

    let answer = 0;

    for (const num of nums) {
        const remainder = num % k;

        for (let prev = 0; prev < k; prev++) {
            dp[prev][remainder] = dp[remainder][prev] + 1;

            answer = Math.max(
                answer,
                dp[prev][remainder]
            );
        }
    }

    return answer;
};

