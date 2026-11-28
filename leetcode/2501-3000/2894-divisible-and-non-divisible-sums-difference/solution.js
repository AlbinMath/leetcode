
var differenceOfSums = function(n, m) {
    let total = n * (n + 1) / 2;

    let q = Math.floor(n / m);

    let num2 = m * q * (q + 1) / 2;
    let num1 = total - num2;

    return num1 - num2;
};

