
var maximumLength = function(nums, k) {
    const dp = new Map();

    const best = new Array(k + 1).fill(0);

    for (const num of nums) {

        if (!dp.has(num)) {
            dp.set(num, new Array(k + 1).fill(0));
        }

        const current = dp.get(num);

        for (let j = k; j >= 0; j--) {

            let same = current[j] + 1;
            let different = 0;

            if (j > 0) {
                different = best[j - 1] + 1;
            }

            current[j] = Math.max(same, different);
            best[j] = Math.max(best[j], current[j]);
        }
    }

    return best[k];
};

