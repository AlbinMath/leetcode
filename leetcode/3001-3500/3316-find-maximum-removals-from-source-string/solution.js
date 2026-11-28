
var maxRemovals = function(source, pattern, targetIndices) {
    const n = source.length;
    const m = pattern.length;

    const target = new Set(targetIndices);

    const dp = new Array(m + 1).fill(Infinity);
    dp[0] = 0;

    for (let i = 0; i < n; i++) {
        const cost = target.has(i) ? 1 : 0;

        for (let j = m; j >= 1; j--) {
            if (source[i] === pattern[j - 1]) {
                dp[j] = Math.min(
                    dp[j],
                    dp[j - 1] + cost
                );
            }
        }
    }

    return targetIndices.length - dp[m];
};

