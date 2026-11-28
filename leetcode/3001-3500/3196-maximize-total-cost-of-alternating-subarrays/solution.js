
var maximumTotalCost = function(nums) {
    let positive = nums[0];
    let negative = -Infinity;

    for (let i = 1; i < nums.length; i++) {
        const x = nums[i];

        const newPositive = Math.max(positive, negative) + x;
        const newNegative = positive - x;

        positive = newPositive;
        negative = newNegative;
    }

    return Math.max(positive, negative);
};

