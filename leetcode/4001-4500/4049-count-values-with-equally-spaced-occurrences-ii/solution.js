
var countSpecialIntegers = function(nums) {
    const positions = new Map();

    for (let i = 0; i < nums.length; i++) {
        if (!positions.has(nums[i])) {
            positions.set(nums[i], []);
        }

        positions.get(nums[i]).push(i);
    }

    let answer = 0;

    for (const indices of positions.values()) {
        if (indices.length < 3) continue;

        const gap = indices[1] - indices[0];
        let special = true;

        for (let i = 2; i < indices.length; i++) {
            if (indices[i] - indices[i - 1] !== gap) {
                special = false;
                break;
            }
        }

        if (special) {
            answer++;
        }
    }

    return answer;
};

