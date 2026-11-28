
var countAlternatingSubarrays = function(nums) {
    let count = 0;
    let length = 0;

    for (let i = 0; i < nums.length; i++) {

        if (i > 0 && nums[i] !== nums[i - 1]) {
            length++;
        } else {
            length = 1;
        }

        count += length;
    }

    return count;
};

