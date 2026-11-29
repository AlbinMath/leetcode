var resilientSubarray = function(nums, k) {
    let n = nums.length;
    let ans = 1;

    function gcd(a, b) {
        while (b !== 0) {
            let temp = b;
            b = a % b;
            a = temp;
        }
        return a;
    }

    let i = 0;

    while (i < n) {
        let r = nums[i] % k;
        let j = i;

        while (j < n && nums[j] % k === r) {
            j++;
        }

        let len = j - i;
        let period = k / gcd(k, r);

        let validLen = 1 + Math.floor((len - 1) / period) * period;

        ans = Math.max(ans, validLen);
        i = j;
    }

    return ans;
};
