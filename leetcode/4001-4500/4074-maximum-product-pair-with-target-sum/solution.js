var maxProductPair = function(nums, target) {
    let maxProduct = -Infinity;
    let answer = [-1, -1];

    for (let i = 0; i < nums.length; i++) {
        for (let j = 0; j < nums.length; j++) {
            if (i !== j &&
                nums[i] > nums[j] &&
                nums[i] + nums[j] === target) {

                const product = nums[i] * nums[j];

                if (product > maxProduct) {
                    maxProduct = product;
                    answer = [i, j];
                }
            }
        }
    }

    return answer;
};
