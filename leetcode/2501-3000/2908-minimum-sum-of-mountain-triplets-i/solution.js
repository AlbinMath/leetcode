
var minimumSum = function(nums) {
    const n = nums.length;
    let minSum = Infinity;

    for (let i = 0; i < n; i++) {
        for (let j = i + 1; j < n; j++) {
            for (let k = j + 1; k < n; k++) {

                if (nums[i] < nums[j] && nums[k] < nums[j]) {

                    const sum = nums[i] + nums[j] + nums[k];

                    minSum = Math.min(minSum, sum);
                }
            }
        }
    }

    return minSum === Infinity ? -1 : minSum;
};

