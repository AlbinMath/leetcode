
var minOperations = function(nums, k) {
    let count = 0;

    for (const num of nums) {
        if (num < k) {
            count++;
        }
    }

    return count;
};

