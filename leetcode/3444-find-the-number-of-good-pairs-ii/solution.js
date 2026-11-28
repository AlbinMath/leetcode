
var numberOfPairs = function(nums1, nums2, k) {
    let maxNum = 0;
    for (const num of nums1) {
        maxNum = Math.max(maxNum, num);
    }

    const freq = new Array(maxNum + 1).fill(0);

    for (const num of nums1) {
        freq[num]++;
    }

    const map = new Map();

    for (const num of nums2) {
        map.set(num, (map.get(num) || 0) + 1);
    }

    let answer = 0;

    for (const [num, count] of map) {
        const divisor = num * k;

        for (let multiple = divisor; multiple <= maxNum; multiple += divisor) {
            answer += freq[multiple] * count;
        }
    }

    return answer;
};

