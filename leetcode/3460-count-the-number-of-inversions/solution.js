var numberOfPermutations = function(n, requirements) {
    const MOD = 1000000007;
    const required = new Map();
    let maxInv = 0;

    for (const [end, cnt] of requirements) {
        required.set(end, cnt);
        maxInv = Math.max(maxInv, cnt);
    }
    let dp = new Array(maxInv + 1).fill(0);
    dp[0] = 1;
    for (let len = 1; len <= n; len++) {
        const next = new Array(maxInv + 1).fill(0);
        let window = 0;
        for (let j = 0; j <= maxInv; j++) {
            window = (window + dp[j]) % MOD;
            if (j >= len) {
                window = (window - dp[j - len] + MOD) % MOD;
            }
            next[j] = window;
        }
        const end = len - 1;
        if (required.has(end)) {
            const target = required.get(end);
            for (let j = 0; j <= maxInv; j++) {
                if (j !== target) {
                    next[j] = 0;
                }
            }
        }
        dp = next;
    }

    return dp[required.get(n - 1)];
};

