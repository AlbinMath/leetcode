var minimumSeconds = function(nums) {
    let n = nums.length;
    let map = new Map();

    for (let i = 0; i < n; i++) {
        if (!map.has(nums[i])) {
            map.set(nums[i], []);
        }

        map.get(nums[i]).push(i);
    }

    let ans = Infinity;
    for (let indices of map.values()) {
        let maxGap = 0;

        for (let i = 0; i < indices.length; i++) {
            let next = indices[(i + 1) % indices.length];

            let gap = (next - indices[i] + n) % n;

            if (gap === 0) {
                gap = n;
            }

            maxGap = Math.max(maxGap, gap);
        }

        ans = Math.min(ans, Math.floor(maxGap / 2));
    }

    return ans;
};
