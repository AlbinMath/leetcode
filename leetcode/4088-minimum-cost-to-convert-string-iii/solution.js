var minCost = function(source, target, rules, costs) {
    const n = source.length;
    const INF = 1e15;

    const rulesByLen = Array.from({ length: 21 }, () => []);

    for (let i = 0; i < rules.length; i++) {
        const [pattern, replacement] = rules[i];
        const wildcards = (pattern.match(/\*/g) || []).length;

        rulesByLen[pattern.length].push({
            pattern,
            replacement,
            cost: costs[i] + wildcards
        });
    }

    const dp = Array(n + 1).fill(INF);
    dp[0] = 0;

    for (let i = 0; i < n; i++) {
        if (dp[i] === INF) continue;

        if (source[i] === target[i]) {
            dp[i + 1] = Math.min(dp[i + 1], dp[i]);
        }

        for (let len = 1; len <= 20 && i + len <= n; len++) {
            const src = source.substring(i, i + len);
            const tgt = target.substring(i, i + len);

            if (src === tgt) {
                dp[i + len] = Math.min(dp[i + len], dp[i]);
                continue;
            }

            for (const rule of rulesByLen[len]) {
                if (rule.replacement !== tgt) continue;

                let matches = true;

                for (let j = 0; j < len; j++) {
                    if (rule.pattern[j] !== '*' &&
                        rule.pattern[j] !== src[j]) {
                        matches = false;
                        break;
                    }
                }

                if (matches) {
                    dp[i + len] = Math.min(
                        dp[i + len],
                        dp[i] + rule.cost
                    );
                }
            }
        }
    }

    return dp[n] === INF ? -1 : dp[n];
};
