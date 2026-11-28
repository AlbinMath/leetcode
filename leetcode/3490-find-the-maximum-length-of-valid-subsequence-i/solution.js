
var maximumLength = function(nums) {
    let evenCount = 0;
    let oddCount = 0;

    for (const num of nums) {
        if (num % 2 === 0) {
            evenCount++;
        } else {
            oddCount++;
        }
    }

    let alternating = 1;
    let previousParity = nums[0] % 2;

    for (let i = 1; i < nums.length; i++) {
        const currentParity = nums[i] % 2;

        if (currentParity !== previousParity) {
            alternating++;
            previousParity = currentParity;
        }
    }

    return Math.max(evenCount, oddCount, alternating);
};

