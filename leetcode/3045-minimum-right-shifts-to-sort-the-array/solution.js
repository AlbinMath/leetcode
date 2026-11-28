
var minimumRightShifts = function(nums) {
    let n = nums.length;
    let breakPoint = -1;
    for (let i = 0; i < n; i++) {
        let next = (i + 1) % n;

        if (nums[i] > nums[next]) {
            if (breakPoint !== -1) {
                return -1;
            }

            breakPoint = i;
        }
    }

    if (breakPoint === -1) {
        return 0;
    }

    return n - breakPoint - 1;
};

