
var occurrencesOfElement = function(nums, queries, x) {
    const positions = [];

    for (let i = 0; i < nums.length; i++) {
        if (nums[i] === x) {
            positions.push(i);
        }
    }

    const answer = [];

    for (const q of queries) {
        const index = q - 1;

        if (index < positions.length) {
            answer.push(positions[index]);
        } else {
            answer.push(-1);
        }
    }

    return answer;
};

