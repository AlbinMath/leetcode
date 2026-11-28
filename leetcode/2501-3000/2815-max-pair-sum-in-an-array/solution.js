var maxSum = function(nums) {
    let map = new Map();
    let ans = -1;

    for (let num of nums) {
        let maxDigit = 0;
        let temp = num;

        while (temp > 0) {
            maxDigit = Math.max(maxDigit, temp % 10);
            temp = Math.floor(temp / 10);
        }

        if (map.has(maxDigit)) {
            ans = Math.max(ans, map.get(maxDigit) + num)
            map.set(maxDigit, Math.max(map.get(maxDigit), num));
        } else {
            map.set(maxDigit, num);
        }
    }

    return ans;
};
