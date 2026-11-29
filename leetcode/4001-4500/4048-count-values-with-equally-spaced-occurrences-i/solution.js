
var countSpecialIntegers = function(nums) {
    const positions = new Map();

    for (let i = 0; i < nums.length; i++) {
        if (!positions.has(nums[i])) {
            positions.set(nums[i], []);
        }

        positions.get(nums[i]).push(i);
    }

    let count = 0;

    for (const indices of positions.values()) {
        if (
            indices.length === 3 &&
            indices[1] - indices[0] === indices[2] - indices[1]
        ) {
            count++;
        }
    }

    return count;
};

