
var maximumSubarrayXor = function(nums, queries) {
    const n = nums.length;

    const xorScore = new Uint32Array(n * n);
    const best = new Uint32Array(n * n);

    for (let i = 0; i < n; i++) {
        const idx = i * n + i;

        xorScore[idx] = nums[i];
        best[idx] = nums[i];
    }

    for (let len = 2; len <= n; len++) {
        for (let i = 0; i + len <= n; i++) {
            const j = i + len - 1;
            const idx = i * n + j;

            xorScore[idx] =
                xorScore[i * n + j - 1] ^
                xorScore[(i + 1) * n + j];

            best[idx] = Math.max(
                xorScore[idx],
                best[(i + 1) * n + j],
                best[i * n + j - 1]
            );
        }
    }
    const answer = [];

    for (const [l, r] of queries) {
        answer.push(best[l * n + r]);
    }

    return answer;
};

