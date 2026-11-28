
var sumOfEncryptedInt = function(nums) {
    let sum = 0;

    for (const num of nums) {
        const digits = String(num);

        const maxDigit = Math.max(...digits.split("").map(Number));

        const encrypted = Number(maxDigit.toString().repeat(digits.length));

        sum += encrypted;
    }

    return sum;
};

