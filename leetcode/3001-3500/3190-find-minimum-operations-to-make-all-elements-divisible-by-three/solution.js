
var minimumOperations = function(nums) {
    let operations = 0;

    for (const num of nums) {
        if (num % 3 !== 0) {
            operations++;
        }
    }

    return operations;
};

