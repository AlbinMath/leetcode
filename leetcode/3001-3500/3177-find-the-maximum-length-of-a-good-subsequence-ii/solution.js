
var maximumLength = function(nums, k) {
    const dp = new Map();

    const best1Len = new Array(k + 1).fill(0);
    const best1Val = new Array(k + 1).fill(-1);

    const best2Len = new Array(k + 1).fill(0);
    const best2Val = new Array(k + 1).fill(-1);

    function updateBest(j, num, len) {
        if (best1Val[j] === num) {
            best1Len[j] = len;
        }
        else if (best2Val[j] === num) {
            best2Len[j] = len;
        }
        else if (len > best1Len[j]) {
            best2Len[j] = best1Len[j];
            best2Val[j] = best1Val[j];

            best1Len[j] = len;
            best1Val[j] = num;
        }
        else if (len > best2Len[j]) {
            best2Len[j] = len;
            best2Val[j] = num;
        }

        if (best2Len[j] > best1Len[j]) {
            [best1Len[j], best2Len[j]] =
                [best2Len[j], best1Len[j]];

            [best1Val[j], best2Val[j]] =
                [best2Val[j], best1Val[j]];
        }
    }

    for (const num of nums) {
        if (!dp.has(num)) {
            dp.set(num, new Array(k + 1).fill(0));
        }

        const current = dp.get(num);

        for (let j = k; j >= 0; j--) {

            let same = current[j] + 1;

            let different = 0;

            if (j > 0) {
                let previousBest;

                if (best1Val[j - 1] !== num) {
                    previousBest = best1Len[j - 1];
                } else {
                    previousBest = best2Len[j - 1];
                }

                different = previousBest + 1;
            }

            current[j] = Math.max(same, different);
            updateBest(j, num, current[j]);
        }
    }

    return best1Len[k];
};

