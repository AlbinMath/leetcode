
var generateKey = function(num1, num2, num3) {
    const s1 = String(num1).padStart(4, "0");
    const s2 = String(num2).padStart(4, "0");
    const s3 = String(num3).padStart(4, "0");

    let key = "";

    for (let i = 0; i < 4; i++) {
        const digit = Math.min(
            Number(s1[i]),
            Number(s2[i]),
            Number(s3[i])
        );

        key += digit;
    }

    return Number(key);
};

