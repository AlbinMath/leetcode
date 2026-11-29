var resilientSubarray = function(nums, k) {
    const n = nums.length;
    let ans = 1;

    function gcd(a, b) {
        while (b !== 0) {
            [a, b] = [b, a % b];
        }
        return a;
    }

    let i = 0;

    while (i < n) {
        const r = nums[i] % k;
        let j = i;

        while (j < n && nums[j] % k === r) {
            j++;
        }

        const len = j - i;
        const period = k / gcd(k, r);

        const validLen =
            1 + Math.floor((len - 1) / period) * period;

        ans = Math.max(ans, validLen);

        i = j;
    }

    return ans;
};
