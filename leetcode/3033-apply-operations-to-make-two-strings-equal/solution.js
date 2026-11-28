
var minOperations = function(s1, s2, x) {
    const n = s1.length;

    const pos = [];

    for (let i = 0; i < n; i++) {
        if (s1[i] !== s2[i]) {
            pos.push(i);
        }
    }

    const m = pos.length;

    if (m % 2 !== 0) {
        return -1;
    }
    if (m === 0) {
        return 0;
    }

    const dp = new Array(m + 1).fill(0);

    dp[1] = x;

    for (let i = 2; i <= m; i++) {
        const cost1 = dp[i - 1] + x;

        const distance = pos[i - 1] - pos[i - 2];
        const cost2 = dp[i - 2] + 2 * distance;

        dp[i] = Math.min(cost1, cost2);
    }

    return dp[m] / 2;
};

